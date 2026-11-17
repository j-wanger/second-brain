---
repo: EveryInc__compound-engineering-plugin
url: https://github.com/EveryInc/compound-engineering-plugin
commit: dd9b7921c9c80498eba84994ff1b8e1e81dbc1db
studied: 2026-11-16
files_read: [README.md, STRATEGY.md, CONCEPTS.md, skills/ce-compound/SKILL.md, tests/skill-eval-cell/README.md, tests/skill-eval-cell/reproducibility.md, tests/skill-eval-cell/hosts.ts, tests/codex-skill-prompt-budget.test.ts, docs/solutions/skill-design/benchmark-review-peer-model-and-reasoning-tier.md, docs/solutions/skill-design/strong-models-mask-defensive-skill-fixes.md, docs/solutions/skill-design/authored-eval-corpora-contain-the-happy-path.md, docs/solutions/skill-design/size-driven-skill-restructure.md, docs/solutions/skill-design/pass-paths-not-content-to-subagents.md, docs/solutions/workflow/measuring-a-packs-effect-needs-non-inferable-rules.md, docs/solutions/developer-experience/always-on-agents-md.md]
---
A cross-harness plugin of coding-agent skills (plan, work, review, compound) that writes each session's lessons into the repo for later runs, plus a heavy eval and test apparatus for keeping skill prose working across Claude Code, Codex and Grok; its docs/solutions folder records many measured skill-design lessons.

## Items

### 1. finding: Benchmarking a cross-model review peer on reversed real bug fixes: dropping reasoning from high to medium held quality within noise at ~30-70% lower token cost; findings-only scoring showed 50% where true detection was 79%; a cheaper model at xhigh tied detection at ~0.30x API cost
file: `docs/solutions/skill-design/benchmark-review-peer-model-and-reasoning-tier.md`
> diff alone") instead of asserting a
>   finding — defensible, since some reversed bugs genuinely cannot be proven from the
>   diff. Scored on findings only, it looked far worse (e.g. 50% vs a true 79%
>   detection) than it was.
file: `docs/solutions/skill-design/benchmark-review-peer-model-and-reasoning-tier.md`
>   cost lever — high to medium held quality within noise at ~30-70% lower token cost —
file: `docs/solutions/skill-design/benchmark-review-peer-model-and-reasoning-tier.md`
>   tied detection for ~70% less spend (~0.30x the API cost). Two intuitions ("high reasoning is worth it,"
file: `docs/solutions/skill-design/benchmark-review-peer-model-and-reasoning-tier.md`
>   hard-diff runs; the mean overstated savings by ~2x versus the median. The robust,
limits: blind judge from a non-arm model family with 3-vote majority; the doc recommends n≥5 per (arm × diff) but does not state the n actually run; results given as ranges across languages; models are gpt-5.6 sol/terra/luna; harness is private; the earlier token-volume write-up is superseded by the API-dollar update

### 2. finding: A matcher scoring 100% merge recall and precision on an authored, blinded corpus scored 20-36% recall (mean 26%) on a duplicate pair captured from a real review, with unchanged bytes
file: `docs/solutions/skill-design/authored-eval-corpora-contain-the-happy-path.md`
> It returned **100% merge recall and 100% merge precision** across every host and model cell.
>
> A later run measured the same matcher — unchanged bytes — against a duplicate pair captured from a real review. **Merge recall was 20-36%**, mean 26%. One trial also produced two false merges.
file: `docs/solutions/skill-design/authored-eval-corpora-contain-the-happy-path.md`
> - **Treat a perfect score as a corpus smell.** 100% across every cell is more often evidence about the inputs than about the mechanism.
limits: the real-material test is one duplicate pair; number of trials not stated

### 3. finding: Injected project rules only show an effect when not inferable from the repo (3/3 with vs 0/3 without on every model; inferable rules gave 3/3 vs 3/3); token effect is model-dependent (12–41% fewer for Claude Opus 5 and Fable 5.1, 9–31% more for GPT-5.6 Sol in 3 of 4 pairs)
file: `docs/solutions/workflow/measuring-a-packs-effect-needs-non-inferable-rules.md`
>    seconds rather than the ISO string). With such rules the paired result was 3/3 with the pack and 0/3 without on every model; with
>    inferable rules it was 3/3 vs 3/3 on three models.
file: `docs/solutions/workflow/measuring-a-packs-effect-needs-non-inferable-rules.md`
> 5. **Report token effects per model, never as a property of packs.** Across 10 pairs: Claude Opus 5 and Fable 5.1 used 12–41% fewer
>    total tokens with a pack (they deliberate less when decisions are settled: narration roughly halved, fewer subagent dispatches and
>    re-edits); GPT-5.6 Sol used 9–31% more in 3 of 4 pairs (it does more work because the rules add requirements it would not
file: `docs/solutions/workflow/measuring-a-packs-effect-needs-non-inferable-rules.md`
> 7. **Include an instruction-file arm before claiming a pack beats the obvious alternative.** The same three rules as `AGENTS.md`
>    bullets matched the pack's 3/3 compliance on all four models — but produced zero citations and zero review findings, and cost
>    more total tokens than the pack arm on three of four (an always-loaded file is paid on every turn).
limits: two rounds, 4 models, 18 pairs and arms; the authors state "A single pair per model is direction only"; the first round's "no pack tax" reading was a Claude-specific effect that replication overturned

### 4. finding: Agents reliably open a reference file named at the point of use (no run failed to open one it needed across 44 runs on three harnesses), but a host that front-loads all references defeats late-read safety paths (Claude 0/1; Codex 1/1, Grok 1/1)
file: `docs/solutions/skill-design/size-driven-skill-restructure.md`
> Across 44 scored runs in the second sweep with a `FILES_READ` line, on five restructured skills:
file: `docs/solutions/skill-design/size-driven-skill-restructure.md`
> Every run that opened none was the same scenario -- `ce-retune`'s Phase 0 refusal, which correctly stops before any reference is needed. **No run failed to open a reference it needed, on any harness**, and Codex opened the most.
file: `docs/solutions/skill-design/size-driven-skill-restructure.md`
> - **Claude (`claude-fable-5`)** read every Phase-5 owner at kernel load -- 18 `Read` calls against 15 distinct reference files before the plan `Write` -- and never re-read `plan-handoff.md` after the write.
file: `docs/solutions/skill-design/size-driven-skill-restructure.md`
> "Reliably followed" was established for *opened*, not *opened at the step*. A front-loading host satisfies the letter of "read X before phase N" while (1) making any late-read safety path unreachable -- in the deletion run Claude completed normally instead of returning `status: blocked` (Claude 0/1; Codex 1/1, Grok 1/1) -- and (2) losing the context saving the extraction exists for, since the whole reference set lands in context before Phase 0 finishes.
file: `docs/solutions/skill-design/size-driven-skill-restructure.md`
> This does not weaken `post-menu-routing-belongs-inline.md` (#714): its 0/5 measurement was a menu whose *only* routing lived in a reference the body mentioned once, in passing.
limits: front-loading result is one run per host (two ce-plan runs per host in total); 44 runs over five skills for pointer-following

### 5. technique: A test ratchet caps every SKILL.md at Codex's 8000-byte prompt bound (CRLF-adjusted) with a shrink-only over-budget list, because host truncation silently keeps only the start of a skill body
file: `tests/codex-skill-prompt-budget.test.ts`
>   test("no skill newly exceeds Codex's 8000-byte prompt bound (CRLF-adjusted)", () => {
file: `tests/codex-skill-prompt-budget.test.ts`
>   test("OVER_BUDGET only lists skills that still exceed the bound (ratchet down)", () => {
file: `tests/codex-skill-prompt-budget.test.ts`
>  * proof the compaction budget is safe. Both truncations keep the START of the file, which is why
>  * a body's ordering is load-bearing: what must survive goes above what may be cut.
file: `docs/solutions/skill-design/size-driven-skill-restructure.md`
> "The cap does not bite today" is true of the shipping path (root manifest schema-less) and not an argument that a body over it is fine: forced onto Codex 0.147's Agent Plugins path, `lfg`'s 28,520-byte body was cut at 8,000 bytes inside its routing section, so steps 1-10 were never injected (#1479).

### 6. technique: Skill evals run each skill on peer agent CLIs with the operator's user-level config, skills and auto memory excluded, and draw read-only boundaries with a tool deny list because an allow list only pre-approves
file: `tests/skill-eval-cell/hosts.ts`
>     // Auto memory is outside the setting sources and would read and write the operator's ~/.claude/projects.
>     env.CLAUDE_CODE_DISABLE_AUTO_MEMORY = "1"
file: `tests/skill-eval-cell/hosts.ts`
>       // --allowedTools only pre-approves; under --dangerously-skip-permissions every
>       // other tool stays callable, so the boundary has to be drawn by --disallowedTools.
file: `tests/skill-eval-cell/README.md`
> Default hosts are the **other two** from the calling harness (Claude Code → Codex+Grok, Codex → Claude+Grok, Grok → Claude+Codex).

### 7. technique: Eval packs are sealed with input and evidence fingerprints and frozen grader hashes, so regrading under current criteria and reproducing the original grade are separate, and a score change under new criteria is not read as model improvement
file: `tests/skill-eval-cell/reproducibility.md`
> Schema-v2 packs freeze each scenario, its original grades, and the grader's
> runtime dependency hashes.
file: `tests/skill-eval-cell/reproducibility.md`
> A score change under a corrected criterion
> is a reassessment, not proof of model improvement. Compare old and new runs under
> the same criteria and grader when measuring improvement.

### 8. idea: A strong model can mask a defensive prompt fix (it already reasons past the bad instruction), so evaluate skill prose across weaker hosts too, control untouched confounds, and add guardrail cases for the opposite failure
file: `docs/solutions/skill-design/strong-models-mask-defensive-skill-fixes.md`
> 1. **Expect a strong model to mask a defensive fix.** A capable model already reasons past literal heuristics in the prose. Adversarial fixtures built to trip a misleading instruction can fail to reproduce the failure because the baseline model overrides the instruction anyway.
file: `docs/solutions/skill-design/strong-models-mask-defensive-skill-fixes.md`
> 4. **Guard both failure directions, not just the one you are fixing.** A change that fixes under-description can silently cause over-inflation.

### 9. finding: Instruction phrasing alone changed tool-call count for the same discovery task: a per-file ancestor walk took 14 Claude Code tool calls vs 2 for find-all-then-filter; Codex used 2 either way
file: `docs/solutions/skill-design/pass-paths-not-content-to-subagents.md`
> | "for each changed file, walk its ancestor directories and check for X at each level" | 14 | 2 |
> | "find all X in the repo, then filter to ancestors of changed files" | 2 | 2 |
limits: none stated (single comparison, trial count not given)

### 10. instance: Pass file paths, not file contents, to subagents; bulk evidence goes to a scratch dossier and the orchestrator carries only a gist (unmeasured)
file: `docs/solutions/skill-design/pass-paths-not-content-to-subagents.md`
> Passing full contents instead makes the orchestrator do read work that may go unused, inflates every sub-agent prompt linearly with the number of reference files, and takes away the sub-agent's judgment about relevance.
file: `CONCEPTS.md`
> A bulk evidence artifact — verbatim quotes with source pointers, gathered by a cheap retrieval agent such as a grounding scout or research distiller — written to scratch storage instead of returned inline, so the orchestrator carries only a short gist and downstream agents read the full dossier themselves.

### 11. instance: Session learnings are written into the repo only when they pass a counterfactual durability bar, in the cheapest form that prevents repeat (test, lint rule, standard, or one learning doc) (unmeasured)
file: `skills/ce-compound/SKILL.md`
> A learning earns its place only when it holds durable project reasoning that is not readily recoverable from the final code, tests, types, comments, or existing documentation, and losing it would plausibly cause recurrence, material risk, or substantial rediscovery. Apply this counterfactual: if the learning document disappeared, would a future engineer reading the final implementation still be likely to repeat the mistake or redo substantial investigation?
file: `skills/ce-compound/SKILL.md`
> **Only the orchestrator writes product files.** Phase 1 subagents write to per-run scratch only, and never touch `<root>/`, project instruction files, or any other tracked path.

### 12. instance: Subagents are assigned semantic cost tiers (extraction, generation, ceiling) rather than hardcoded model names; when per-agent model choice is unavailable, cost control falls back to read budgets and output caps (unmeasured)
file: `CONCEPTS.md`
> A semantic cost class for a dispatched sub-agent — extraction (cheapest capable, for retrieval and quoting), generation (mid-tier, for evidence-driven work and mechanical verification), or ceiling (the orchestrator's own model, inherited by omitting any model selection) — declared once per Skill and referenced by tier name so model names never hardcode into skill content.

### 13. instance: A model's identity in cross-model runs counts as verified only from the serving side's receipt, never from request parameters or the model's own text (unmeasured)
file: `CONCEPTS.md`
> A run's model identity is verified only by such a receipt — never by the request parameters or the model's own text — and outputs without one are labeled as requested-but-unverified; logic that weights cross-model agreement follows the receipt, not the request.
