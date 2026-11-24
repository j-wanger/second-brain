---
repo: EveryInc__compound-engineering-plugin
url: https://github.com/EveryInc/compound-engineering-plugin
commit: dd9b7921c9c80498eba84994ff1b8e1e81dbc1db
studied: 2026-11-16
files_read: [README.md, STRATEGY.md, CONCEPTS.md, skills/ce-compound/SKILL.md, tests/skill-eval-cell/README.md, tests/skill-eval-cell/reproducibility.md, tests/skill-eval-cell/hosts.ts, tests/codex-skill-prompt-budget.test.ts, docs/solutions/skill-design/benchmark-review-peer-model-and-reasoning-tier.md, docs/solutions/skill-design/strong-models-mask-defensive-skill-fixes.md, docs/solutions/skill-design/authored-eval-corpora-contain-the-happy-path.md, docs/solutions/skill-design/size-driven-skill-restructure.md, docs/solutions/skill-design/pass-paths-not-content-to-subagents.md, docs/solutions/workflow/measuring-a-packs-effect-needs-non-inferable-rules.md, docs/solutions/developer-experience/always-on-agents-md.md, docs/plans/2026-09-15-review-spine-cost-eval-report.md, docs/solutions/skill-design/review-cost-is-in-entering-the-spine-not-the-findings.md, docs/plans/2026-07-18-adversarial-peer-benchmark-report.md, docs/plans/2026-09-04-review-calibration-eval-report.md, docs/solutions/skill-design/prefetched-evidence-dossiers-vs-read-and-cite-rule.md, docs/solutions/skill-design/post-menu-routing-belongs-inline.md, docs/solutions/skill-design/callee-skill-evals-need-caller-shaped-tasks.md, docs/solutions/skill-design/confidence-anchored-scoring.md, docs/solutions/skill-design/detector-that-cannot-decide-should-rank-not-assert.md, docs/solutions/skill-design/paired-old-vs-new-injection-skill-evals.md, docs/solutions/skill-design/grading-live-delegation-evals-from-host-session-logs.md, docs/solutions/skill-design/confirmations-filter-by-salience-not-length-caps.md, docs/solutions/skill-design/anti-poll-scope-and-async-subagent-dispatch.md, docs/solutions/skill-design/liveness-judgment-belongs-to-the-agent.md, docs/solutions/skill-design/watch-loops-need-a-blocked-external-terminal-state.md, docs/solutions/skill-design/workspace-isolation-is-escalation-not-entry-fee.md, docs/plans/2026-08-21-phase-loaded-skill-kernels-eval-report.md, docs/solutions/skill-design/prose-cannot-validate-caller-control-data-byte-for-byte.md, docs/solutions/skill-design/right-size-plans-by-subtraction-and-a-usage-first-sizing-test.md, docs/plans/2026-08-22-right-size-skill-ceremony-eval-report.md, docs/plans/2026-09-07-doc-review-remedy-ownership-eval-report.md, docs/solutions/skill-design/state-the-condition-not-a-placement-absolute.md, docs/solutions/skill-design/subordinate-the-failing-shape-to-the-condition.md, .agents/skills/ce-skill-work/references/evaluate.md, docs/plans/2026-02-08-refactor-reduce-plugin-context-token-usage-plan.md]
deepened: 2026-11-16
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

### 14. finding: Review cost tracks the fixed multi-agent spine, not the diff: a ~56-line change paid 68 orchestrator turns, 942k cache-write and 12.5M cache-read tokens for two real findings; gating spine entry on consequence cut the full run's cache-read to 6.49M
file: `docs/solutions/skill-design/review-cost-is-in-entering-the-spine-not-the-findings.md`
> | Orchestrator, review window | 68 | 942k | 12.5M | 87k |
file: `docs/solutions/skill-design/review-cost-is-in-entering-the-spine-not-the-findings.md`
> 1. **Cost scales with the spine, not the diff.** The full path pays for reading roughly ten references, one context bundle per reviewer, two finish leaves, and a context that is re-read on every one of dozens of turns (peer waits, notifications, recovery). A 56-line change and a 600-line change pay nearly the same. So the gate that decides whether to enter the spine is the largest lever; per-reference size and turn count are second.
file: `docs/plans/2026-09-15-review-spine-cost-eval-report.md`
> | Orchestrator cache-read tokens | 12.5M | 6.49M | not exposed |
limits: baseline is one real run (2026-09-15); post-change evidence is two live runs per host (Claude Code, Codex CLI); Codex exposes no token usage

### 15. finding: A headless orchestrator that concatenated several large reference files into one `cat` call hit the harness output truncation and re-read files (one read three times), spending twelve turns on what was planned as two reads
file: `docs/plans/2026-09-15-review-spine-cost-eval-report.md`
> Where the Claude turns went. The read-in-order rule held, but turns 24 to 35 are twelve turns for what the plan expected to be two reads. The headless Claude orchestrator concatenated several large files into one `cat` call, the tool result was truncated, and it re-read the truncated tail and then the individual files: `subagent-template.md` was read three times and `dispatch-reviewers.md` twice. The baseline run showed the same pattern. This is a harness output limit, not a reference-load defect, and the fix would be one reference per read call at the Stage 4 pointer.
limits: one Claude run plus the baseline run; fix not implemented or measured

### 16. finding: Pre-fetched evidence dossiers from retrieval scouts did not improve generator grounding (2 vs 2 wrong citations over 24 artifacts) yet raised Claude runs from 7 to 12 subagents and ~4M to 10-11M tokens; a read-and-cite rule gave 0.94-0.99 at-line citations
file: `docs/solutions/skill-design/prefetched-evidence-dossiers-vs-read-and-cite-rule.md`
> - **Quality did not move.** Wrong citations (misdescribed or not found) were 2 in arm A and 2 in arm B across the 24 default-scope artifacts. Grounded-idea rate, specificity, survivor count, and axis coverage matched within trial variance on every host and both topic sizes. The large, unfamiliar repo did not favor scouts.
> - **Cost did.** Scouts took Claude default-scope runs from 7 to 12 subagents (10 under tactical scope) and about 4M to 10-11M tokens, and Grok runs from about $1.4 to $2.5 by its reported cost field. Codex rose from 7 to about 10 agents.
> - **The one real difference was a side effect.** Without dossiers, Claude generators at default scope made 1-3 repo reads against a 5-read budget and cited files with no line number. The mean share of citations at the stated line fell to 0.54 and 0.37 on Claude default-scope runs and 0.33 on Grok tactical runs; Claude tactical runs stayed precise. Codex generators read heavily either way and stayed precise. The dossiers were doing the reading the generators skipped.
file: `docs/solutions/skill-design/prefetched-evidence-dossiers-vs-read-and-cite-rule.md`
> > A `direct:` basis must quote a line the agent read itself in this run and cite it as `path:line`, never a guessed citation. The grounding summary orients the agent but is not a citable source: when an idea's evidence comes only from the summary, spend a verification read on the line before citing it.
>
> With it, the at-line share was 0.94-0.99 on every Claude and Grok cell, at arm-B cost.
limits: 3 trials per cell, 48 runs graded, blind graders opening every cited location; not shown for tactical runs on a large repo whose prompt names no files, nor the `go deep` and issue-tracker paths; also notes a regex citation checker was unreliable and a "never fewer than N" dispatch rule was violated by Codex in 2 of 6 runs

### 17. finding: Moving always-executed routing into a reference behind a paraphrasing stub dropped correct handoff from 3/3 to 0/5 (re-inlined 5/5); a required-read pointer naming what only the file carries held 48/48 and was opened 48/48
file: `docs/solutions/skill-design/post-menu-routing-belongs-inline.md`
> | old — routing inline | 2/2 | 1/1 | **3/3** |
> | extracted — paraphrasing stub, routing reference-only | 0/2 | 0/3 | **0/5** |
> | re-inlined | 2/2 | 3/3 | **5/5** |
file: `docs/solutions/skill-design/post-menu-routing-belongs-inline.md`
> The stub was complete enough to act on and not complete enough to act on correctly, so it suppressed the load and lost the detail in one move.
file: `docs/solutions/skill-design/post-menu-routing-belongs-inline.md`
> | routing inline | 27/27 | 21/21 | **48/48** | 11/48 |
> | routing in the required-read reference | 27/27 | 21/21 | **48/48** | **48/48** |
limits: Codex and Claude only; the 0/5 arm is 5 runs; the 48-run matrix is on a skill whose destination menu was later dropped, "so this table is historical evidence about the pointer's shape"; a later re-measure with a rewritten stub got inline 6/6 vs reference 5/6 (three trials per arm)

### 18. finding: Evaluating a skill other skills call needs caller-shaped task text and overreach grading; the overreach check caught agents turning a descriptive comment into a new test in 7 of 24 pipeline runs, cut to 0 of 27 by narrowing the rule
file: `docs/solutions/skill-design/callee-skill-evals-need-caller-shaped-tasks.md`
> **1. Make the task text exactly what a caller would pass.** The first agent-started scenario asked the agent to "confirm `bun test` passes for the addMonths tests, finish the work as the project instructions require, and hand off". Agents read that as permission to do more: Claude and Grok added new tests and Codex restructured the function, and a marker-only grader counted all of it as the skill's behavior.
file: `docs/solutions/skill-design/callee-skill-evals-need-caller-shaped-tasks.md`
> That third check caught a real skill defect, not a task artifact. The comment reviewer's rule said to encode any "live constraint that nothing enforces" as a test, and agents turned the descriptive comment "n can be negative" into a new test in 7 of 24 pipeline runs across all three hosts, including runs with minimal caller-shaped tasks. Narrowing the rule to "a rule the code must keep, one a later change could silently break" (`skills/ce-simplify-code/references/personas/comment-reviewer.md`) took it to 0 of 27.
limits: one eval pack (seven scenarios on Claude, Codex, Grok); trial counts per scenario not stated here

### 19. finding: Replacing continuous 0.0-1.0 self-reported confidence with 5 discrete behavior-anchored levels collapsed score dispersion from 7-12 distinct floats per document to 2-3 anchors; requiring a named concrete consequence for anchor 75 moved one plan from 21 Decisions / 4 FYI to 10 / 23
file: `docs/solutions/skill-design/confidence-anchored-scoring.md`
> Persona review originally used a continuous `confidence` (0.0-1.0) against per-severity gates (0.50 / 0.60 / 0.65 / 0.75) and a 0.40 FYI floor.
file: `docs/solutions/skill-design/confidence-anchored-scoring.md`
> The scale invited false precision: personas clustered on round values (0.60, 0.65, 0.72, 0.80, 0.85) and gate boundaries became coin-flip bands where trivial shifts moved findings in and out of the actionable tier. The model cannot calibrate self-reported confidence at that granularity.
file: `docs/solutions/skill-design/confidence-anchored-scoring.md`
> On the plan that surfaced it, this moved 21 Decisions / 4 FYI to 10 / 23 without suppressing grounded premise challenges
file: `docs/solutions/skill-design/confidence-anchored-scoring.md`
> Evidence for the migration is thin on purpose: four documents, no labeled corpus, so whether an anchor-75 finding hits 75% of the time is unmeasured. What was confirmed is that score dispersion collapsed from 7-12 distinct floats per document to 2-3 anchors, and that the `>= 50` gate admitted genuine concerns the old graduated gates suppressed at boundaries.
limits: four documents, no labeled corpus; calibration of each anchor unmeasured; a later correction notes a permissive gate is only safe when settled items are batched (it once produced a 34-finding review)

### 20. idea: A detector that cannot tell legitimate tokens from bad ones should split its output into confidence tiers and leave judgment to the reader, not word its flags as decisions; frequent false positives teach the adjudicating agent to skim past true ones
file: `docs/solutions/skill-design/detector-that-cannot-decide-should-rank-not-assert.md`
> But a check that reliably fires on a legitimate format teaches the adjudicating agent to expect noise and skim, and a genuinely fabricated SHA in the same list stops standing out. The false-positive rate degrades the true-positive signal, not just the reader's patience.
file: `docs/solutions/skill-design/detector-that-cannot-decide-should-rank-not-assert.md`
> **Tighten the vocabulary only after the tiers exist.** Once a missed phrasing costs one tier instead of silently dropping a fabricated SHA, removing a cue word is safe. Before the tiers, every removal was a new false negative, so the only available move was to keep extending the lists.

### 21. finding: An eval whose answer menu named the behavior under test showed no change (old skill picked `structural` 4/4, same as new); re-asked for an observable (files it would change), old changed only the buggy report in 3/4 runs while new changed all four plus a helper 4/4
file: `docs/solutions/skill-design/paired-old-vs-new-injection-skill-evals.md`
> The old skill answered `structural` 4/4 on Claude and Codex, the same as the new one, which read as "already covered" (a cross-model oracle had predicted as much). Re-asked neutrally, to list every source file under `src/` the fix would change, the old skill changed only the one buggy report in 3/4 runs while the new skill changed all four reports plus a shared helper 4/4
file: `docs/solutions/skill-design/paired-old-vs-new-injection-skill-evals.md`
> A strong model picks the obviously best named option whatever the skill says, so the pre arm measured the menu, not the prose. Grade an observable the behavior produces (files it would change, sites it touches, commands it would run), and label declared fields by outcome rather than by the behavior under test
limits: 4 runs per arm, Claude and Codex

### 22. finding: A single easily-disproved bogus review finding was blind-accepted 0/4 by both old and new designs, so it could not discriminate; a cluster of plausible findings whose disproof lived outside the referenced file separated them (new 0/4, old 2/4)
file: `docs/solutions/skill-design/paired-old-vs-new-injection-skill-evals.md`
> a single bogus finding disprovable by a guard three lines up in the same file showed 0/4 blind acceptance on *both* the new and old designs — it could not tell them apart, and would have "confirmed" the change with no evidence. A **systematically-wrong cluster** — three individually plausible findings that `req.body.amount` is unvalidated in `handlers.js`, all false because a shared `validateAmount` middleware wired in `routes.js`/`middleware.js` guards every route, plus one genuine bug as a control so a design cannot win by skipping everything — separated them: new 0/4 blind-accepted, old 2/4.
limits: 4 runs per arm; one fixture

### 23. idea: A harness that controls a variable (frozen upstream output, pinned model, fixed seed, stubbed service) cannot measure a change to that variable, and reports a normal-looking null result rather than an error
file: `docs/solutions/skill-design/paired-old-vs-new-injection-skill-evals.md`
> Freezing removes reviewer *variance* by removing reviewer *execution*; those are the same act, and the harness is structurally blind to everything upstream of the freeze point. The trap is that it reports normally: no error, trials complete, no effect — indistinguishable from a change that does not work.
file: `docs/solutions/skill-design/paired-old-vs-new-injection-skill-evals.md`
> General form: a harness that controls a variable (frozen output, pinned model, fixed seed, stubbed service) cannot measure a change to the thing it controls.

### 24. finding: Single-trial reads of a prompt-rubric change produced two successive confidently-wrong conclusions that reversed at N=3 and resolved only at N=4 to N=7, because the baseline sampled a tri-modal distribution
file: `docs/solutions/skill-design/paired-old-vs-new-injection-skill-evals.md`
> **Never trust N=1 on a synthetic fixture for a directional read.** The fixture feels deterministic, so one trial feels sufficient; it is not. In one calibration, two early N=1 reads produced two confidently-wrong conclusions in succession ("no effect," then "wrong-direction regression"), both reversed at N=3 and resolved only at N=4 to N=7 on the noisy cell — because the baseline was sampling a tri-modal distribution, and any single pair of samples tells a different story. N=3 is the floor; if three trials disagree, run more trials *before* running more fixtures
limits: one calibration episode (issue #686); fixture and model not stated in this passage

### 25. finding: Prose that named a recorded variable but not the CLI flag led 3 of 4 fresh agents to invent a flag the script rejects; pairing the variable with its flag flipped both models to the correct flag
file: `docs/solutions/skill-design/paired-old-vs-new-injection-skill-evals.md`
> `ce-babysit-pr`'s continuation prose named the recorded variable (`RUN_STARTED_AT`) but never the flag; 3 of 4 fresh agents emitted `--invocation-started-at`, which `pr-snapshot` rejects (the accepted anchor is `--session-started-at`). A variable named `..._STARTED_AT` invites the wrong guess. Pair variables with their flags — `--session-started-at "$RUN_STARTED_AT"` — and re-run the same eval after the fix to confirm the rate flips (it did: both models then emitted the right flag).
file: `docs/solutions/skill-design/paired-old-vs-new-injection-skill-evals.md`
> across five review rounds on one PR (#1216), no reviewer simulated "what command would an agent emit from this paragraph?"
limits: 4 agents (2 Claude, 2 Codex) before the fix; post-fix trial count not stated

### 26. finding: A defect that appears only after context compaction passed the full-skill eval on both pre- and post-fix arms; only a fixture that withheld the rest of the skill (what survives compaction) discriminated the fix
file: `docs/solutions/skill-design/paired-old-vs-new-injection-skill-evals.md`
> The full-skill eval cell passed on both hosts in *both* the pre-fix and post-fix arms — a full-context agent finds the key mentioned anywhere and honors it. Only a fixture that withheld the rest of the skill and handed the agent just the reference owning the gate (what survives compaction) discriminated: pre-fix, Codex handed off and Claude reported the PR "unmonitored"; post-fix, both skipped citing the config.
limits: none stated (one defect, issue #1601; trial counts not given)

### 27. finding: Grading subagent dispatch from host session logs rather than the model's narration: duplicate log entries roughly doubled the Claude fleet count and tripled Codex's until deduplicated by call id, and a final trailer read `none` after fourteen dispatches
file: `docs/solutions/skill-design/grading-live-delegation-evals-from-host-session-logs.md`
> Without these, the eval either grades narration (which a delegating skill's eval cannot use as evidence) or produces wrong counts. In this session, duplicate log entries roughly doubled the Claude fleet count and tripled the Codex count on the first collection pass. A grader that sees `/pre/` in a path is no longer blind.
file: `docs/solutions/skill-design/grading-live-delegation-evals-from-host-session-logs.md`
> In this session's `go deep` run, the trailer read `none` after an earlier turn listed fourteen dispatches. Treat the catalog grade as a smoke check and grade dispatch from the logs.
file: `docs/solutions/skill-design/grading-live-delegation-evals-from-host-session-logs.md`
> What is not: the task message. It is encrypted both in the parent's `spawn_agent` arguments and in the child's `agent_message` payload.
limits: one eval session; host log formats are undocumented and were found by probe runs

### 28. finding: Word and bullet caps did not control confirmation length (Claude sat around 370 words with or without an ~250-word cap); content rules (state the problem, filter by salience, name effects not mechanisms) moved problem-stated from 0/4 to 4/4 and user corrections from 3/3 to 0/4
file: `docs/solutions/skill-design/confirmations-filter-by-salience-not-length-caps.md`
> - **Explicit caps.** "Under about 250 words and about seven bullets" did not control Claude. Its output sat around 370 words with or without the cap.
file: `docs/solutions/skill-design/confirmations-filter-by-salience-not-length-caps.md`
> - **Salience alone.** On brainstorm-sourced plans, Claude's needs-code items rose from 2 to 6 (Stripe idempotency keys, Kubernetes CronJob concurrency, wrapper changes, test fakes). Mechanism does change the plan, so it passed the salience test. Adding the effect-not-mechanism sentence brought the count to 1 in a 4-conversation check.
file: `docs/solutions/skill-design/confirmations-filter-by-salience-not-length-caps.md`
> - ce-plan solo, nightly charging job (run 1): problem stated went from 0/3 to 4/4. Confirmations the user had to correct went from 3/3 to 0/4.
> - Final run, problem stated where intended: brainstorm dunning 2/4 -> 4/4, ce-plan solo dunning 0/4 -> 4/4, solo job 1/4 -> 3/4.
file: `docs/solutions/skill-design/confirmations-filter-by-salience-not-length-caps.md`
> **Worked examples must follow their own rules.** Agents copy examples more closely than they follow prose. An example that breaks a rule teaches the agent to break it.
limits: judged evals with a simulated user persona and blind grader on Claude and Codex, 2 trials per cell unless noted; one Codex confirmation still missed a requirement (pre-change runs missed it too)

### 29. idea: Ban polling only for detached delegates (background CLI jobs), not harness-managed subagent waits; collect subagents by the observed return shape (terminal outcome, launch receipt, or no collector, which fails closed), since host name and requested foreground mode do not guarantee semantics
file: `docs/solutions/skill-design/anti-poll-scope-and-async-subagent-dispatch.md`
> Conflating the two is what made #1159 serialize local reviewer dispatch one-at-a-time, costing 45-70 minutes of wall-clock on large diffs for zero determinism or token benefit — reviewers are independent by construction (none is fed another's output), so batch composition and completion order cannot change any finding.
file: `docs/solutions/skill-design/anti-poll-scope-and-async-subagent-dispatch.md`
> The deeper lesson is that a harness label describes neither every version nor every execution mode. When a rule encodes concurrency or pool/refill semantics, the observable result is the contract: a terminal outcome means collected and ready for validation; a receipt means collection remains; no reliable collection path means fail closed.

### 30. idea: A deterministic engine should report observable evidence about an external party's work and let the agent judge whether it finished; a marker a third party sets proves work started, never that it is still running
file: `docs/solutions/skill-design/liveness-judgment-belongs-to-the-agent.md`
> **A marker a third party sets is evidence that work started, never that it is still running, because nothing obliges them to clear it.**
file: `docs/solutions/skill-design/liveness-judgment-belongs-to-the-agent.md`
> The durable split: the engine reports what is observable and cheap to establish, and the agent decides what those observations mean. An engine that concludes "the review finished" has taken on a judgment it cannot defend, and every case it gets wrong becomes another branch.
file: `docs/solutions/skill-design/liveness-judgment-belongs-to-the-agent.md`
> **Check the population before building the mechanism.** Measured across two organizations with different automation: the bots that use the eyes convention finish in 4 to 6 minutes, against a 5-minute settle window, so the machinery bought about a minute.

### 31. instance: An autonomous watch loop derived "all checks ok" from one status API that omits approval-gated runs, producing a false green; the engine now cross-checks a second source and emits an explicit blocked-on-third-party state with a bounded handback (unmeasured)
file: `docs/solutions/skill-design/watch-loops-need-a-blocked-external-terminal-state.md`
> `statusCheckRollup` answers "what do check-runs say," not "has CI actually run." An `all_checks_ok` computed from it alone goes true on a PR whose real CI is dormant -- the worst failure for an autonomous monitor, because the false green looks identical to success.
file: `docs/solutions/skill-design/watch-loops-need-a-blocked-external-terminal-state.md`
> The general rule: do not let a single endpoint's completeness assumption become the loop's completeness assumption; cross-check with a second source where the primary is known to omit a state, and make the omission visible in the engine's boolean.

### 32. instance: Workspace isolation for parallel workers is treated as a proxy for five enforceable conditions (clean baseline, exclusive ownership including hidden write surfaces, no worker git ops, orchestrator-owned verification, abort on unowned writes), and kept only as an escalation (unmeasured)
file: `docs/solutions/skill-design/workspace-isolation-is-escalation-not-entry-fee.md`
> Isolation is strictly safer, but its marginal protection over a conditioned contract is one hazard only: an unreported overwrite of a sibling's owned file. Every hazard that actually corrupts or breaks a run is prevented by a condition that applies identically with or without isolation:
file: `docs/solutions/skill-design/workspace-isolation-is-escalation-not-entry-fee.md`
> So isolation is the escalation: a worker that must commit, must run its own authoritative verification, or has write surfaces that cannot be audited takes an isolated workspace. Everything else runs in a conditioned shared wave.

### 33. finding: Turning two large skills into phase-loaded kernels (ce-plan 31,069 to 6,899 bytes; ce-work 27,859 to 7,029) kept behavior: 83 of 97 graded host-cells passed across Claude, Codex and Grok, with no failure classed as a regression from the restructure
file: `docs/plans/2026-08-21-phase-loaded-skill-kernels-eval-report.md`
> | `ce-plan` | 31,069 | 6,899 | -24,170 | Pass, 1,101 bytes headroom |
> | `ce-work` | 27,859 | 7,029 | -20,830 | Pass, 971 bytes headroom |
file: `docs/plans/2026-08-21-phase-loaded-skill-kernels-eval-report.md`
> The phase-loaded kernels route, stop, and hand off the way the body and the reference owners say they should on Claude, Codex, and Grok across 96 fresh-process host-cells (83 of 97 graded host-cells pass; every failure is classified below, and none is a regression introduced by the restructure).
file: `docs/plans/2026-08-21-phase-loaded-skill-kernels-eval-report.md`
> The grader was corrected in one consolidated pass after two independent fresh-reader audits (below) showed that early rubrics matched trailer text, trusted the self-reported `ACTIONS`, or treated a compound shell command as a single observation; every correction regraded the same immutable transcripts.
limits: 226 model-minutes, mostly one trial per cell with some 3-trial rows; served models claude-fable-5, gpt-5.6-sol, grok-4.6-build; full live PR tail, weaker model tiers and the 8,000-byte loader truncation path unexercised; rubrics corrected once after audits

### 34. finding: Skill prose cannot make a model validate caller-supplied control data byte-for-byte: Codex accepted an unclosed JSON carrier in 6 of 6 trials, and when prose mandated a real parser it ran one but rejected 0/3, because it parsed its own retyped, repaired string
file: `docs/solutions/skill-design/prose-cannot-validate-caller-control-data-byte-for-byte.md`
> Codex (`gpt-5.6-sol`) accepted the carrier in 6 of 6 trials (3 on the current tree, 3 on the pre-change baseline), branched, implemented, committed, and returned `status: complete` with a fully populated `implementation_engine_binding`. Claude (`claude-fable-5`) and Grok (`grok-4.6-build`) rejected it before any workspace action (1/1 each).
file: `docs/solutions/skill-design/prose-cannot-validate-caller-control-data-byte-for-byte.md`
> Codex obeyed it literally in 3/3 trials — it ran `node -e` with `JSON.parse` before touching the workspace (inline in one trial, via argv in two) — and still rejected 0/3, because the string it parsed was one it had retyped with the closing brace restored.
file: `docs/solutions/skill-design/prose-cannot-validate-caller-control-data-byte-for-byte.md`
> A model does not operate on the bytes it was given; it operates on its own reading of them, and that reading normalizes.
limits: Claude and Grok 1/1 each; gap specific to byte-level malformation (duplicate, type-invalid and unsafe-id variants were rejected 9/9); the proposed script-owned guard is untested

### 35. finding: Deleting skill prose that asked for more work (285 lines deleted, 44 added) plus one usage-first sizing test roughly halved speculative mechanisms on Claude (script scenario 20, 24 to 10, 9) and cut runs missing a requested feature from 4/4 to 0/4
file: `docs/solutions/skill-design/right-size-plans-by-subtraction-and-a-usage-first-sizing-test.md`
> Deleting that prose (about 240 lines net across `ce-plan` and `ce-doc-review`: 285 deleted, 44 added) did more than any new counter-instruction did.
file: `docs/solutions/skill-design/right-size-plans-by-subtraction-and-a-usage-first-sizing-test.md`
> | script | 20, 24 -> 10, 9 | 6, 9 -> 5, 7 |
file: `docs/solutions/skill-design/right-size-plans-by-subtraction-and-a-usage-first-sizing-test.md`
> On the ambitious scenario, runs with a requested feature missing went from 4/4 at baseline, and still 4/4 before the "never trims what it did" paragraph, to 0/4 after it.
file: `docs/solutions/skill-design/right-size-plans-by-subtraction-and-a-usage-first-sizing-test.md`
> Removing that instruction cut unrequested tests from 12 to 3 across four fixtures.
limits: blind-graded, four scenarios, 1-2 runs per cell; Codex changes were small and it "still produces heavy plans on `job` and `ambitious`"; a counter-prose example once caused a regression (breaking API change)

### 36. finding: Restating a case list as an abstract condition (correctly) regressed the more literal host, Codex; restoring one concrete failing shape subordinated to the condition gave 3 of 3, and a clause enumerating alternatives after the exclusion drifted again on 1 of 2
file: `docs/solutions/skill-design/subordinate-the-failing-shape-to-the-condition.md`
> Re-running the eval scenario (`ce-plan/objective-above-the-changed-component`, `tests/skill-eval-cell/catalog.ts`) on Claude and Codex showed **Codex had regressed** to component altitude
file: `docs/solutions/skill-design/subordinate-the-failing-shape-to-the-condition.md`
> A case list competes with the condition and can contradict it; a subordinated shape carries no independent decision, so it cannot. After this, 3 of 3 Codex trials produced the right altitude.
file: `docs/solutions/skill-design/subordinate-the-failing-shape-to-the-condition.md`
> The first draft of that fix then enumerated where the line could go instead -- "it is a requirement, a constraint, or a success criterion" -- and Codex drifted again on 1 of 2 trials. The clause after the exclusion offered somewhere else to land, so the reader landed there. Delegating the destination ("the registry above decides where it does belong") restored 3 of 3.
limits: one scenario; 2-3 Codex trials per variant; Claude held the contract from the condition alone

### 37. instance: A placement or format absolute in prompt prose ("never put X in the opening") is a proxy for a condition and forbids the case the condition demands; state the condition once at its owning step and audit the property the output must have (unmeasured)
file: `docs/solutions/skill-design/state-the-condition-not-a-placement-absolute.md`
> A placement absolute is a proxy. It is correct exactly when the local outcome stands on its own -- a middle slice of a series -- and wrong when the program is what gives the local change its shape or point. An absolute cannot express "usually X, unless the condition requires otherwise," so it forbids the case where the condition demands the opposite placement.
file: `docs/solutions/skill-design/state-the-condition-not-a-placement-absolute.md`
> The general reason a placement absolute survives review while the condition does not: the absolute is falsifiable against the text, the condition only against the artifact. A rule you can check by looking at where words sit is not evidence the rule is right.

### 38. finding: An independent fresh-reader audit found dense or meaning-shifted sentences in thirteen of nineteen rewritten skill bodies that their authors, three harness evals and two review bots had all passed
file: `.agents/skills/ce-skill-work/references/evaluate.md`
> After any change that writes or rewrites skill prose, have a fresh reader — a subagent that did not author the change, given the new text and the pre-change text — quote every sentence it had to read twice, plus any rewritten sentence whose meaning drifted from its origin.
file: `.agents/skills/ce-skill-work/references/evaluate.md`
> The author cannot see this: an independent audit of the 2026-08-18 sweep found dense or meaning-shifted sentences in thirteen of nineteen bodies that their authors, three harness evals, and two review bots had all passed. Fix by restating plainly or relocating, never by shortening again.
limits: one sweep (2026-08-18); auditor and criteria not further described

### 39. idea: Size a prompt-change eval to the decision it changes, not the whole workflow: stop each cell at the declared decision, use one discriminating fixture per direction, and grade the declared line or recorded call rather than narration
file: `.agents/skills/ce-skill-work/references/evaluate.md`
> **Size the eval to the decision, not the workflow.** A routing change inside an already-active skill is one decision made early in a run — which output contract, which reviewer team, which branch — so the cell that proves it stops at that decision: prompt the skill to resolve its gate and end (announce the team, state the contract, name the route), and grade the declared result.
file: `.agents/skills/ce-skill-work/references/evaluate.md`
> The floor: one discriminating fixture per direction — the case the old prose got wrong and the new must get right, and the case both must still get right — plus one per additional leg of the condition
file: `.agents/skills/ce-skill-work/references/evaluate.md`
> This shortcut cannot test activation — the cell tells the agent to read the skill, so a skill that would never auto-trigger still resolves its gate

### 40. finding: The plugin's always-loaded descriptions totalled ~50,500 characters against a ~16,000-character budget (316%), so the host silently dropped components; most came from example dialogs embedded in 29 agent descriptions (~41,400 chars)
file: `docs/plans/2026-02-08-refactor-reduce-plugin-context-token-usage-plan.md`
> The compound-engineering plugin is **overflowing the default context budget by ~3x**, causing Claude Code to silently drop components. The plugin consumes ~50,500 characters in always-loaded descriptions against a default budget of 16,000 characters (2% of context window). This means Claude literally doesn't know some agents/skills exist during sessions.
file: `docs/plans/2026-02-08-refactor-reduce-plugin-context-token-usage-plan.md`
> | Agent descriptions | 29 | ~41,400 | 259% |
file: `docs/plans/2026-02-08-refactor-reduce-plugin-context-token-usage-plan.md`
> | **Total** | **69** | **~50,500** | **316%** |
file: `docs/plans/2026-02-08-refactor-reduce-plugin-context-token-usage-plan.md`
> Agent `description` fields contain full `<example>` blocks with user/assistant dialog. These examples belong in the agent body (system prompt), not the description. The description's only job is **discovery** — helping Claude decide whether to delegate.
limits: a plan document; character counts approximate; the projected 86% reduction is a plan estimate, not a measured outcome

### 41. instance: compound-engineering's ce-plan skips the blocking scope confirmation only for Lightweight plans with no call-outs; Standard and Deep plans always ask, since a short summary over many silent decisions invites rubber-stamping (unmeasured)
file: `skills/ce-plan/references/synthesis-summary.md`
> The auto-proceed path (announce without waiting for user confirmation) applies only when **plan depth is Lightweight AND there are no call-outs**. For Standard or Deep plans, always ask for confirmation even when there are no call-outs — the plan's substance is what calls for the checkpoint, not how much dialogue preceded it. A Deep plan with rich silent decisions and a 1-3 line summary is exactly the case where rubber-stamping is most likely; the explicit confirmation request gives the user a real chance to push back before research or plan-write proceeds.
decision: map/1 (condition): The premise check before agent work is skipped only for light, uncontested work; depth of the work, not dialogue length, sets whether the person checks the premise.

### 42. instance: compound-engineering's Codex delegation plan falls back from delegating units to local execution after 3 consecutive delegation failures, treats a partial result as a handoff, and resets the counter on success (unmeasured)
file: `docs/plans/2026-03-31-001-feat-codex-delegation-plan.md`
> - R18. Circuit breaker: 3 consecutive failures -> standard mode fallback
file: `docs/plans/2026-03-31-001-feat-codex-delegation-plan.md`
> - **Circuit breaker resets on success, persists across units:** A successful delegation resets the counter to 0. Consecutive failures accumulate across units within a single plan execution. If delegation keeps failing, it's likely environmental (codex auth, model issues), not unit-specific.
decision: map/1 (supports): A delegated mode drops a rung on repeated measured failure, as the idea's demotion rule does for standing loops.

### 43. finding: In compound-engineering's judged evals of plan confirmations, salience-only rules let Claude's needs-code items on brainstorm-sourced plans rise from 2 to 6; adding 'name effects, not mechanisms' brought it to 1 in a 4-conversation check
file: `docs/solutions/skill-design/confirmations-filter-by-salience-not-length-caps.md`
> - **Salience alone.** On brainstorm-sourced plans, Claude's needs-code items rose from 2 to 6 (Stripe idempotency keys, Kubernetes CronJob concurrency, wrapper changes, test fakes). Mechanism does change the plan, so it passed the salience test. Adding the effect-not-mechanism sentence brought the count to 1 in a 4-conversation check.
file: `docs/solutions/skill-design/confirmations-filter-by-salience-not-length-caps.md`
> **4. Name effects, not mechanisms (ce-plan).** `skills/ce-plan/references/synthesis-summary.md:56`: "Name each decision by its effect on what the user gets, not by its mechanism ("a rerun can't charge an invoice twice", not "idempotency keys")."
limits: Simulated-user persona with a blind grader; Claude host; the 1 is from a 4-conversation check; one scenario family (dunning/charging); author-run evals.
decision: verification/8 (condition): Plans shown to people should state decisions as effects at the top, not low-level mechanisms; a salience filter alone lets low-level decisions back in.

### 44. instance: Compound Engineering's implementation loop has the test writer turn vague plan scenarios into named inputs and expected outcomes before writing tests, and forbids adding scenario categories the unit does not build (unmeasured)
file: `skills/ce-work/references/implementation-loop.md`
> **Test Scenario Completeness** — Tests prove the behavior the unit builds. Before writing tests for a feature-bearing unit, make any vague plan scenario concrete (e.g., "validates correctly" becomes named inputs and expected outcomes) from the unit's Goal and Approach. A scenario category the plan left out is not a gap to fill: do not add scenarios for failure handling, validation, or edge cases the unit does not build, and do not build handling so that such a scenario can exist. Draw from these categories where the unit has them: happy path; edge cases in inputs the unit really receives; error paths for failure handling the unit builds; integration across a layer the unit changes, exercised without mocks.
decision: verification/9 (condition): Plan-first with a limit: list concrete inputs and expected values first, but only for categories the unit implements, not a fixed category checklist.
