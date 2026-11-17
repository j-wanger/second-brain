---
repo: kodustech__kodus-ai
url: https://github.com/kodustech/kodus-ai
commit: b759339a7435bd8c6064ff349cd7a65c1c5a033c
studied: 2026-11-16
files_read: [README.md, evals/README.md, docs/quality-signals.md, evals/investigation/README.md, evals/scorer/README.md, evals/verifier-verdict/README.md, evals/review-rounds/README.md, evals/kody-rules/README.md, evals/approval-risk/pilot-review.md, libs/agent-harness/README.md, libs/agent-harness/infrastructure/policies/budget.policy.ts, libs/agent-harness/infrastructure/policies/force-finalize.policy.spec.ts, libs/agent-harness/infrastructure/policies/force-text-finalize.policy.ts, libs/code-review/infrastructure/agents/core/model-strictness.ts, evals/funnel/README.md, evals/funnel/stage-run.js, evals/funnel/verify/README.md, evals/funnel/dedup/README.md, evals/funnel/anchoring/README.md, evals/heavy-recall/README.md, evals/prose-recovery/README.md, evals/prose-recovery/targets.json, evals/memories/README.md, evals/memories/targets.json, evals/structured-outputs/README.md, evals/parse/README.md, evals/format/README.md, evals/repo-instructions/README.md, evals/repo-instructions/targets.json, evals/investigation/agreement/README.md, evals/review-rounds/results/2026-10-13/README.md, evals/review-rounds/results/2026-10-15/README.md, evals/review-rounds/results/2026-10-16/README.md, evals/dedup-groups/README.md, evals/conversation/README.md, evals/custom-agents/README.md, libs/llm/README.md, libs/llm/byok-to-vercel.ts, scripts/analyzer-prevalence/README.md, scripts/security-benchmark/README.md, AGENTS.md]
deepened: 2026-11-16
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

### 11. finding: Given a repository's CLAUDE.md, the review finder reported convention violations (claude-sonnet-5-5: 20/25 and 21/25 sites) but posted 0/25, because it rated them low and the default medium severity filter dropped them all.
file: `evals/repo-instructions/targets.json`
>         "claude-sonnet-5-5, controlled: calibrated 2026-10-18 from 2 local runs on fa51040a1: 0/25 and 0/25 sites posted; the finder reported 20/25 and 21/25 (10 and 9 instruction findings, none shipped). floor = observed = 0.",
file: `evals/repo-instructions/README.md`
> - **shippedRate**: posted `repo_instruction` findings over the finder's. The finder rates a convention break `low`, so the default `medium` severity filter drops most of them.
limits: 2 runs per model on 25 violation sites; on gpt-6-sol and kimi 6/25, 2/25 and 4/25, 4/25 posted; the instruction text is written by the case builder.

### 12. finding: A review agent given its earlier comments as history still reposted them: rule findings reposted 133/150 times on main and 15/150 after a dedicated repeat check judged each finding before the dedups, while must-post findings stayed at 145/150 vs 147/150; comments past the 40-entry history reposted 5 in 5.
file: `evals/review-rounds/results/2026-10-15/README.md`
> | Kody Rules repost, reasoning off | 133/150 | 15/150 |
> | Kody Rules new site or other rule, must post | 145/150 | 147/150 |
> | Kody Rules repost, reasoning high, P18–P22 | 25/25 | 0/25 |
file: `evals/review-rounds/results/2026-10-13/README.md`
> - **The earlier comment is beyond the 40 most recent (P18–P21):** the repost
>   still happens 5 times in 5, because the comment never reaches the prompt.
limits: DeepSeek v4 flash via a BYOK slot, 5 reps per case; judge gemini-3-flash-preview, stated as not comparable with runs under the gpt-5.6-luna judge; other tier-0 models at 2 reps on the nightly set.

### 13. finding: Swapping the eval's match judge from claude-sonnet-4-6 to claude-haiku-4-5 agreed on 98.8% of 254 pairs (κ 0.93), shifted downstream per-PR recall by −0.3 pp and was ~1.6× faster, so the cheaper judge was promoted.
file: `evals/investigation/agreement/README.md`
> | **claude-haiku-4-5** | **98.8%** | **0.93** | 91.7% | 95.7% | 0.94 | 1992 ms | **promoted** · highest agreement |
file: `evals/investigation/agreement/README.md`
> **Promoted `claude-haiku-4-5`** as the default `JUDGE_MODEL` (`../recall-judge.js`):
> κ=0.93 vs Sonnet (highest agreement of the candidates), downstream recall shift
> −0.3 pp (≪ noise), **~1.6× faster** (1992 vs 3188 ms) and a fraction of Sonnet's
file: `evals/investigation/agreement/README.md`
> 254 real pairs (finders: gpt-5.4 + claude-sonnet-4-6, `--set=pr`, 8 PRs). Ground
> truth = the incumbent Sonnet judge's label; metrics are the candidate's agreement
limits: 254 pairs from 8 PRs; ground truth is the incumbent Sonnet judge, not human labels; Sonnet match rate only 9.1% (23/254); cross-PR SEM about 5–6 pp; Gemini not scored (key denied).

### 14. finding: When a finder run ends in prose only, a recovery call re-structures the prose into findings; a recovery prompt asking for "every finding the prose describes" leaked dismissed hypotheses (13 and 12 findings from 8 and 7 of 18 dismiss cases), while the replacement scored 40/40 on three models.
file: `evals/prose-recovery/README.md`
> Deliberate break: the recovery prompt of #1938's report, which asks for every finding the
> prose describes, leaks dismissed hypotheses on the dismiss cases (`targets.json` records it).
file: `evals/prose-recovery/targets.json`
>         "Measured on the prompt #1938 replaced (two runs, 2026-10-26), claude-sonnet-4-6 by its API route: 32/40 and 33/40, all 16 findings extracted, 13 and 12 findings leaked from 8 and 7 of the 18 dismiss cases. That run is the deliberate break of evals/README.md rule 7.",
>         "2026-10-28, the tier-0 models on the BYOK route, two runs each on fae1d3139: deepseek-v4-flash@fireworks, gpt-6-sol and claude-sonnet-5-5 40/40 on both. floor = min(mean - 2 binomial SE, (n - 2) / n) over the 40 checks, rounded down: 0.95. The floors of 2026-10-26 (claude-sonnet-4-6, kimi-k2.7-code, deepseek-v4.1-flash@fireworks) were on ids no eval runs any more and are removed."
limits: 32 hand-written cases (40 checks) with invented code; two runs per model; matching by file only.

### 15. finding: Team memories passed to the review finder as "Team Conventions" in its system prompt decided paired cases (quiet where intended, flag where wrong): 9 of 10 right with memories, 6 of 10 with them filtered out.
file: `evals/memories/targets.json`
>         "deepseek-v4-flash@fireworks (the nightly model): calibrated 2026-10-16 from 2 local runs on parity/a-review-path 03bf13ba8, the review through production's stage (evals/shared/review-stage.js) with the memories written by KodyRulesService.createOrUpdate, the managed route: 9 and 9 of 10 (mean 90%), the same case wrong in both (config-read-through-config), so the paired per-case difference was 0 on every case. floor = mean - 2 binomial SE over the 10 cases (0.710), rounded down to a whole case: 7 of 10 still pass. Deliberate break (memories filtered out in KodyRulesValidationService, memoryRules=0 in all 10 prompts): 6 of 10, GATE FAILED, exit 1.",
file: `evals/memories/README.md`
> to the finder as "Team Conventions" in its system prompt (`formatMemoryRules`,
limits: 10 cases written for the eval with invented code; two runs; DeepSeek v4 flash for the with/without comparison.

### 16. finding: An LLM dedup of review comments behind an embedding-based merge guard joined 47 of 48 gold duplicate pairs with the embedder and 10 of 48 without it, since the guard falls back to a lexical veto.
file: `evals/dedup-groups/README.md`
> `--embedder=none` runs without it, as a self-hosted install without the platform's
> OpenAI key, and records that it was asked (`environment.embedderRequested`). On the
> first 2 PRs of the controlled set at `f4f6855cf`: 47 of 48 gold pairs joined with the
> embedder, 10 of 48 without.
file: `evals/funnel/dedup/README.md`
> behind its merge guard (the platform's embedder, `API_OPEN_AI_API_KEY`, for the
> semantic tier; without it the guard falls back to its lexical veto, as in
limits: first 2 PRs of the controlled set only; no repeat count stated.

### 17. technique: Per-stage loss attribution for a multi-step agent pipeline: one production run is frozen as a snapshot of what each step received, then each later step is re-run alone on its frozen input with production code, counting which known bugs reach it and survive.
file: `evals/funnel/stage-run.js`
> // What every stage eval over the frozen snapshot shares (evals/funnel/<stage>):
> // for each nightly PR, the input production's step received in the snapshot's
> // review (snapshot.js) goes through that step's production method again, with
file: `evals/funnel/README.md`
> Each step runs alone on its own frozen input, not chained, so a loss is the
> step's.

### 18. technique: Structured output is enabled per provider from a conservative allowlist; a provider that rejects json_schema is cached for the process as unsupported and the call retried once as json_object, with the schema written into the prompt on json_object routes.
file: `libs/llm/byok-to-vercel.ts`
> // The allowlist in `shouldEnableJsonSchema` is conservative on purpose
> // but can guess wrong: a model we trusted may stop honoring json_schema,
> // or a custom proxy we trusted may be older than we thought. Rather
> // than fail the call we mark the offending provider:model combination
> // "json_schema-unsupported" in a process-scoped cache and retry once
> // with the flag off (SDK downgrades to `response_format: json_object`,
file: `libs/llm/README.md`
>   declaration and the request body cannot drift. On a `json_object` route the
>   wire carries NO schema, so the executor writes the schema — and the word
>   "json", which those providers require — into the prompt itself (#1916).
file: `evals/structured-outputs/README.md`
> If you're not sure — leave the prefix out. The retry-on-error wrapper
> catches a wrong "off" decision (slow first call, then fine), while a
> wrong "on" decision would silently regress the dedup/fallback paths
> for that provider.

### 19. finding: A reply agent judged on paired cases that differ only in whether the developer is right still read the code with its sandbox tools removed (26 of 27 checks, via MCP GitHub tools) but fell to 19 of 27 with both code-access routes removed.
file: `evals/conversation/README.md`
> They come in pairs that differ only in whether the developer is right, so the
> reply has to come from reading the code.
file: `evals/conversation/README.md`
> The agent reaches the code two ways, the sandbox and the MCP's GitHub tools:
> with only the sandbox tools removed it still reads it (26 of 27); with both
> removed it cannot, and the run falls below the floor (19 of 27,
limits: 9 cases written for the eval with invented code, 27 checks; model and run count not stated in the README.

### 20. finding: Deterministic security analyzers are noisy as inputs to a reviewer: stock rule packs gave 38 in-diff findings for 1 true positive on a 50-PR corpus and gitleaks 11 findings, all false; a precision computed across both tranches had reported an artifact 90.9%.
file: `scripts/security-benchmark/README.md`
> It is also the wrong shape for the failure mode we actually measured. Running
> stock rule packs over those 50 PRs produced **38 in-diff findings for 1 true
> positive**; gitleaks produced **11 findings, all false**. Our problem is
> precision, not recall — so this benchmark scores both.
file: `scripts/security-benchmark/README.md`
> guaranteed high and mean nothing. An earlier version of this script reported
> 90.9% precision that way; it was an artifact.
limits: the 50-PR corpus is a logic-bug corpus with zero secrets and zero vulnerable dependencies, so recall cannot be scored on it.
