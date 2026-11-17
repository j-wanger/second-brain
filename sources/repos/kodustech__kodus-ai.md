---
repo: kodustech__kodus-ai
url: https://github.com/kodustech/kodus-ai
commit: b759339a7435bd8c6064ff349cd7a65c1c5a033c
studied: 2026-11-16
files_read: [README.md, evals/README.md, docs/quality-signals.md, evals/investigation/README.md, evals/scorer/README.md, evals/verifier-verdict/README.md, evals/review-rounds/README.md, evals/kody-rules/README.md, evals/approval-risk/pilot-review.md, libs/agent-harness/README.md, libs/agent-harness/infrastructure/policies/budget.policy.ts, libs/agent-harness/infrastructure/policies/force-finalize.policy.spec.ts, libs/agent-harness/infrastructure/policies/force-text-finalize.policy.ts, libs/code-review/infrastructure/agents/core/model-strictness.ts]
---
An open-source AI code-review agent (finder agents, a separate verifier, dedup and severity steps) with a home-grown agent harness and an extensive eval suite that gates review quality per step and per model.

## Items

### 1. finding: Native strict (grammar-constrained) tool use on Claude cut finder recall from 0.357 to 0.100 on a 15-PR A/B (true positives 15 to 4), so strict mode is left off and a text fallback handles format errors.
file: `libs/code-review/infrastructure/agents/core/model-strictness.ts`
>  * Anthropic (Claude) is intentionally NOT enabled: measured on the finder-recall
>  * eval, native strict tool use CRATERS recall — the grammar-constrained sampling
>  * roughly halves the findings the model produces (recall 0.357 -> 0.100 on a
>  * 15-PR A/B, tp 15 -> 4). Format correctness is not worth that loss; the format
>  * omission is handled by the harness's text-fallback instead.
limits: 15 PRs, one A/B; model version not stated; a code comment notes Gemini with strict on scores 11.6% and that whether the cause is the same is untested.

### 2. finding: 20% of production verifier runs (31 of 154) delivered no verdict, and 16 of 24 sampled died on the final step still calling tools; fail-open then kept every such candidate, making the verifier a no-op for that fifth.
file: `libs/agent-harness/infrastructure/policies/force-text-finalize.policy.ts`
>  * The failure it removes: a verify run that spends every step investigating and
>  * is cut off with no verdict at all. Measured on 2026-09-19 over 154 production
>  * verifier runs — 31 (20%) produced no verdict, and 16 of 24 sampled died on the
>  * final step still calling tools. The gate then fails open and keeps the
>  * candidate, so the verifier is a no-op for that fifth of the fleet.
file: `evals/verifier-verdict/README.md`
> Issue #1937: the verifier wrote `{"keep": false}` in its final text instead of
> calling `submitVerdict`. Only the tool payload was read, so the refutation was
> discarded and the finding published with rationale
> `no parseable verdict — kept by default`.
limits: one capture of 154 runs on 2026-09-19; the README says two captures ten days apart disagreed and the fleet mix moves week to week.

### 3. technique: Step-budget policies in the agent loop: escalating "encourage" then "urgent" notes as steps run out, injected only when the band changes to keep the prefix cache; in the last 2 steps either restrict tools to the done tool or (for text-contract agents) nudge to answer and remove tools on the final step.
file: `libs/agent-harness/infrastructure/policies/budget.policy.ts`
>  * Cache-friendly: a band note is injected ONLY on the step the band changes
>  * (Gemini implicit prefix caching — re-injecting the same note every step
>  * would invalidate the cache). The policy tracks the last emitted band.
file: `libs/agent-harness/infrastructure/policies/budget.policy.ts`
>             note: `STEP BUDGET: you are on step ${stepNumber}/${maxSteps}. Final steps before the submit is forced. Synthesize findings from the evidence already collected. Do NOT start new exploration threads unless verifying a specific named hypothesis.`,
file: `libs/agent-harness/infrastructure/policies/force-finalize.policy.spec.ts`
>     it('restricts to ONLY the done tool in the last 2 steps', () => {
file: `libs/agent-harness/infrastructure/policies/force-text-finalize.policy.ts`
>         // NOTE, not a tool gate: the model may still investigate if it judges it
>         // necessary. The only thing this removes is the excuse for ending with
>         // nothing.

### 4. finding: Adding "report EVERY occurrence" to the rules agent's prompt raised occurrence recall from 37% to 82% and line precision from 54% to 72%, with specificity unchanged at 100% (14 PRs, gpt-5.4, 3 runs).
file: `evals/kody-rules/README.md`
> stopping, because its category prompt never asked it to enumerate. The fix
> (`kody-rules-agent.provider.ts`, "report EVERY occurrence") was validated on the
> 14-PR set, gpt-5.4, 3 runs:
>
> | metric              | WITHOUT fix | WITH fix |
> |---------------------|-------------|----------|
> | file-level recall   | 86%         | 89%      |
> | **occurrence recall** | **37%**   | **82%**  |
> | line precision      | 54%         | 72%      |
> | specificity         | 100%        | 100%     |
limits: 14 PRs, gpt-5.4, 3 runs; measured on the earlier replay engine that the current eval replaced.

### 5. finding: Vendor-default reasoning effort is a benchmark confounder: on the same 30 cases deepseek-v4-flash produced 49k output tokens per case and gpt-5.6-luna 5.9k (8x), so rankings must declare the reasoning config.
file: `evals/scorer/README.md`
> The harness does not force an effort level, so each vendor applies its own default —
> and they diverge sharply. Measured on the light 30: `deepseek-v4-flash` produced **49k
> output tokens per case** and `gpt-5.6-luna` **5.9k** — 8x, both "on the default".
>
> That means a ranking without this field bakes in vendor calibration as if it were
> model quality.
limits: none stated

### 6. idea: An eval must drive the production entry point with production's inputs, tools and model route, supplying only data; otherwise its number describes a product that is not shipped.
file: `evals/README.md`
> An eval measures one step of the review with production's own code. If it runs anything production does not, its number describes a product we don't ship.
file: `evals/README.md`
> 1. **Run production's code, never a copy.** Call the highest production entry point of the step. If what you need is written inline in a bigger method, extract it into a production function and call it from both the step and the eval. Copied glue drifts, and the drift shows only in the eval.
> 2. **The eval supplies data, nothing else.** Datasets, the org's stored config, the repository at the PR's head. Read intermediate results by wrapping a production method, never by replacing one. No hand-written stand-ins for engine services.

### 7. instance: Eval gating discipline: paired must-act/must-not cases, floors set from two runs of the same commit under a named judge, exit codes 0/1/2 separating "below floor" from "not measured", and a drop confirmed by a second run before alerting (unmeasured).
file: `evals/README.md`
> 7. **Prove it can fail.** Cases come in pairs (the step must act / must not), and a deliberate break turns the eval red before it merges.
file: `evals/README.md`
> 9. **Floors come from runs.** Two runs of the same commit, the paired per-case difference, written in the eval's `targets.json` with the judge it holds under. Never in code, docs or PR text.
> 10. **Exit codes mean something.** 0 pass, 1 below the floor, 2 not measured with the reason logged. At most 5% of cases unmeasured; beyond that, exit 2. Every runner ends with `process.exit`.
> 11. **Alerts stay rare and true.** A drop alerts only after the confirming run; infra never mentions anyone.

### 8. technique: Separate running from scoring: the expensive agent run writes a submission file with findings, usage and trace, and a cheap scorer re-judges it, so changing the judge does not mean re-running every model.
file: `evals/scorer/README.md`
> Separates **scoring** from **running**. `run-recall.js` used to do both in one pass
> and discard the model's findings. Consequences: changing the judge meant re-running
> every model (one pass costs US$ 15–80 per model; the judge costs cents), the site had
> no data for the trace pages, and no third party could take part.

### 9. idea: Keep the in-loop policy (steers each step of the trajectory) separate from the post-run verifier (judges each output candidate), with generator and evaluator distinct.
file: `libs/agent-harness/README.md`
> | `AgentPolicy` | controle **in-loop, por step** | `prepareStep` (steer) + `shouldStop` (parar) |
> | `Verifier<T>` (+ `Verdict`) | avaliador **pós-run, por candidato** | o padrão Splits: gerador ≠ avaliador |
file: `libs/agent-harness/README.md`
> Policy guia UMA execução; verifier julga a SAÍDA dela. São pontos de controle
> diferentes — **verify não é policy.**

### 10. instance: Multi-round review evals inject sandbox failures (dead, dies mid-verify, one file unreachable, flaky then recovers) and prior-round suggestion histories to check that findings whose premise was never read are not shipped and repeats are not reposted (unmeasured).
file: `evals/review-rounds/README.md`
> - `dies-in-verify` is alive for the finder and dead from the first verifier run,
>   which the runner detects by wrapping the real `LlmVerifier.verify`;
> - `dies-after-reading:<path>` dies right after `<path>` is read (the premise was
>   read before the death);
> - `dead-for:<path>` fails every read of `<path>` and hides it from grep, the
>   rest works (the premise is the one thing that could not be read);
> - `flaky:<K>` fails the first K calls, then answers (the sandbox comes back);
