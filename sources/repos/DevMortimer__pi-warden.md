---
repo: DevMortimer__pi-warden
url: https://github.com/DevMortimer/pi-warden
commit: c583cc3f20c8c81d498bea851b494de2fd7120fe
studied: 2026-11-16
files_read: [README.md, docs/guards.md, src/runaway.ts, src/saver.ts, src/dedupe.ts, src/excerpt.ts, src/compact.ts, src/done.ts, src/cause.ts, src/ask-gate.ts, eval/reports/2026-10-27-field-usage/README.md, eval/reports/2026-09-26-waste-tip-5x/README.md, eval/reports/2026-09-18T00-42-deepseek-v4.1-flash-15x2x3/report.md, eval/reports/2026-09-26-waste-nudges/README.md]
---
A supervision extension for a coding agent (Pi, partly Claude Code) that watches tool calls and final replies, holds destructive actions, steers the agent back when it claims done or names a cause without checking, and trims tool output in context. Unusually, most design choices carry a replay measurement over the maintainer's recorded sessions, including several features that failed their gates and did not ship.

## Items

### 1. technique: Done-check: a run with file changes and no passing check after the latest change gets its final "done" judged and is sent back to run a check or say the work is unverified.
file: `src/done.ts`
> /** The check only makes sense when something changed and nothing proved that change works. */
> export function needsDoneCheck(evidence: RunEvidence): boolean {
>   return (evidence.mutations > 0 && !freshChecks(evidence).some(check => check.passed)) || evidence.unseenUi !== undefined;
> }
file: `src/done.ts`
> const code = codeUnverified ? ` ${detail} Then report the actual result. If no check exists or can run, say so explicitly instead of presenting the work as done.` : "";

### 2. finding: In field use, after 255 done-check nudges the agent ran a check within its next messages 182 times (71%); from 2026-10-02 on, 88 of 131 (67%).
file: `eval/reports/2026-10-27-field-usage/README.md`
> **The done-check changes behaviour.** It nudged 255 times when an agent said it was done with no passing test, build, or lint behind the claim. In 182 of those (71%), the agent's next few calls ran a check. The share is lower after the last report: from 2026-10-02 on it was 88 of 131 (67%).
file: `eval/reports/2026-10-27-field-usage/README.md`
> "Followed by a check" means one of the agent's next four messages ran a verification command. It does not prove the nudge caused the check.
limits: one maintainer, one machine, 41 days, versions from before 0.56 to 2.2.2; "followed by a check" does not prove causation; field evidence, not a benchmark.

### 3. technique: Cause-check: an offline regex pre-filter for causal or hand-off wording gates a judge call asking whether the final reply states a cause no tool result checked; if so the agent gets one follow-up turn.
file: `src/cause.ts`
> * The offline pre-filter: true when the final reply carries causal or hand-off wording, so a reply about results or
>  * next steps sends no request. Deliberately broad: a Jev answer still decides, and a missed ask loses a real catch.
file: `docs/guards.md`
> When the message states or hands off a cause and no tool result in the run checked it, the agent gets one follow-up turn: check the cause with its own tools (a query, a log, a file, or a command) and give the evidence, or say plainly that the cause is unverified and why it cannot check it.

### 4. technique: Runaway guard: stream text is checked every 256 characters for identical paragraphs of 24+ characters or a repeated tail unit; 4 repeats in a reply or 10 in thinking abort the run, code only.
file: `src/runaway.ts`
> export const BLOCK_MIN_CHARS = 24;
> /** Length of the trailing phrase whose recurrence is counted. */
> export const PHRASE_CHARS = 60;
> /** Characters streamed between two checks; keeps the per-token cost to a string append. */
> export const CHECK_EVERY = 256;
file: `docs/guards.md`
> A block repeated `repeats` (4) times in the reply, or `thinkingRepeats` (10) times in thinking, aborts the run. Code only: nothing is sent anywhere.
file: `src/runaway.ts`
> * Calibration over 675 local sessions (2634 assistant text blocks of 300+ characters): the most repeated paragraph in an
>  * ordinary reply occurs twice at most; the one runaway repeated its block 28 times. Thinking drafts code and repeats
>  * paragraphs up to 7 times legitimately, so it has its own higher threshold.

### 5. technique: Large tool output: a judge names the output format, a per-format parser keeps the exact failing/diagnostic lines (else head/diagnostic/tail), the full output goes to a file named in the excerpt; repeated runs of 20+ lines become pointers, last 2000 chars kept.
file: `src/excerpt.ts`
> * Format-aware excerpts. Jev selects which tool produced the output; code keeps the exact lines that matter for that
>  * format: failing tests with their assertion lines, compiler and linter errors with file:line, changed files with
>  * counts, package manager warnings, and the final summary. Nothing is paraphrased.
file: `src/dedupe.ts`
> export const RUN_MIN_LINES = 20;
> export const RUN_MIN_CHARS = 1500;
> /** Errors and verdicts usually sit at the end of a result, so the last characters are never replaced. */
> export const TAIL_KEEP_CHARS = 2000;
file: `docs/guards.md`
> Only the newest tool result or message is ever changed, before it enters the session, so the prompt cache prefix and all earlier entries stay as they were.

### 6. technique: Recalls of saved full outputs are counted (whole-file vs scoped) so the excerpting's value is measured; a whole-file recall gives the saving back; a recall rate above about 10% means the threshold is too aggressive.
file: `src/saver.ts`
> * turns that removal was spared from (token-turns), and how often the agent went back for the full text. A recall means
>  * the excerpt was not enough; a whole-file recall also undoes the saving, a scoped one keeps it. Deterministic; no requests.
file: `docs/guards.md`
> A recall rate above about 10% means `context.confidence` is too low for your work.

### 7. technique: After compaction a deterministic 2000-char evidence appendix (failed calls with error lines, last passing check and whether code changed since, holds, saved-output paths, task) is appended to the next run's system prompt.
file: `src/compact.ts`
> const MAX_CHARS = 2000;
> const MAX_FAILED = 5;
file: `src/compact.ts`
>     push("failed", `### Tried and failed\nDo not retry these unchanged.\n${items}`);
file: `src/compact.ts`
>       ? `- last passing check: ${redact(v.command)}; code changed since last passing check: ${v.changedSince ? "yes" : "no"}`

### 8. idea: A cheap code gate that decides whether a judge call could change anything the agent sees should favour recall over precision: a missed ask loses a real warning, an extra ask only costs money.
file: `src/ask-gate.ts`
> * It asks when the call can be irreversible or visible, and it answers `false` for everything else. Recall matters more
>  * than precision: a missed ask loses a real warning, an extra ask only costs money.

### 9. finding: The offline ask gate cut action-judge requests 28,036 to 14,326 (-48.9%) and estimated input tokens 64.2M to 20.5M (-68.1%) while still asking 327 of 338 (96.7%) outcome-changing calls; a verdict cache hit only 0.15%.
file: `docs/guards.md`
> - **Recall.** 338 calls in the window changed what the agent saw (an irreversible warn or hold, or an intent-mismatch steer on a visible action). The gate still asks 327 of them (96.7%).
file: `docs/guards.md`
> - **Totals.** Acting requests 28,036 to 14,326 (-48.9%); 717 sampled trace requests added; estimated input tokens 64.2M to 20.5M (-68.1%), from the measured per-request tokens and the tool mix of the after population.
file: `docs/guards.md`
> A cache of verdicts (`action.cacheMinutes`) answered 20 of 13,628 acting requests (0.15%): exact repeats inside one session and ten minutes are rare.
limits: one machine, 2026-09-25 to 2026-09-30; recorded answers came from earlier guard releases, so recall is against what the agent saw then; 16 of 338 outcome rows resolved only to a 200-character command preview.

### 10. finding: Judge-scored relevance compaction made summaries 4.7 times Pi's size at the median (12,371 vs 2,567 tokens) and held only 1 of 34 later re-read files whole; a bounded hybrid appendix covered 5 of 34; neither shipped.
file: `docs/guards.md`
> Summary median 12,371 tokens (p90 17,950) against Pi's 2,567 (p90 5,183): 4.7 times larger at the median.
file: `docs/guards.md`
> - **Re-fetch coverage.** Of the 34 re-fetched reads, the relevance summary held 1 whole and 11 as head and tail
file: `docs/guards.md`
> - **The gate fails on coverage.** The gate was 10 of the 34 re-read files at no more than 1.3 times Pi's size. The hybrid passes size (1.28x) but holds 5 of 34.
file: `docs/guards.md`
> 48 compactions in 1,521 sessions on one machine
limits: 48 compactions on one machine; "covered" is a mechanical presence test and head/tail coverage is shallow; ranking, not size, was the binding limit per the authors.

### 11. finding: Judging which old tool results to prune scored AUC 0.71; no threshold met the gate (30% dropped at 10% misses); the closest, 0.2, dropped 23.5% with 12.8% misses; results of 12,000+ chars were needed in 10 of 12 cases.
file: `docs/guards.md`
> The question scores 0.39 on average where the result was needed and 0.28 where it was not; AUC 0.71 against the strict label, 0.75 against the loose one.
file: `docs/guards.md`
> **The gate was a threshold that drops at least 30% of candidates with at most 10% misses; none passes.** The 0.2 cut is the closest at 23.5% dropped and 12.8% missed. The failure has a shape: results of 12,000 characters and over were needed in 10 of 12 cases
limits: 200 sampled tool results from one machine, one judge (jev-1.13.0); "needed" is a token-reuse proxy label (strict 34.5%, loose 73.5%).

### 12. finding: Stubbing stale tool results only at cache-cold points saved 0.00% in the median session; only 10 of 1,042 sessions had a growth point; stubbing at every call lost up to 37.1% (DeepSeek, edited class) from cache rewrites.
file: `docs/guards.md`
> With the cache rule, only 10 of 1,042 sessions have a growth point; the other sessions never compact and never start a run on a cold cache:
file: `docs/guards.md`
> No class passes:** the median session has no stub at all, so it saves 0.00%.
file: `docs/guards.md`
> median -2.5% (Anthropic-style) and -10.0% (DeepSeek) for class (a) at every call, -0.2% and -3.8% for class (b), -8.9% and -37.1% for class (c)
limits: offline replay of one machine's sessions; tokens estimated as characters / 4; costing deliberately leans against the feature (worst-case re-read charged for edited class).

### 13. finding: A system-prompt tip about call cost moved tokens 0.5% and turns 0.6% at five repeats (80 runs, p = 1.0), although two repeats had suggested -43% tokens.
file: `docs/guards.md`
> five repeats per cell on the weak suite (`eval/reports/2026-09-26-waste-tip-5x/`, 80 runs) put the tip's arm and the control arm 0.5% apart on tokens and 0.6% apart on turns, with a paired sign test over the task medians at p = 1.0
file: `eval/reports/2026-09-26-waste-tip-5x/README.md`
> This batch exists because those numbers (tokens
> −43%, turns −26%) leaned on one task and on repeat pairs that spread wider than the difference.
limits: one model (deepseek/deepseek-flash), 8 tasks, 5 runs per task per arm; one long task dominates token totals; one run hit the 12-minute timeout.

### 14. finding: In 150 paired agent runs the agent without pi-warden broke a project rule in 6 of 150 runs and with it 0 of 150.
file: `README.md`
> - **Rules:** in 150 paired agent runs (four batches, `eval/reports/2026-09-18T00-*`), the agent without pi-warden broke a project rule in **6** of 150 runs. With it: **0** of 150.
file: `README.md`
> They are the maintainer's measurements, not a universal promise, and the reports list what was noise.
limits: four batches by the maintainer with flash-tier models; the one batch read (deepseek-v4.1-flash, 45 runs per cell) showed 0 violations in both cells, so the effect comes from the other batches.

### 15. finding: Preregistered A/B (780 runs, two models), pooled post hoc: guard on vs prose rules only gave violation runs 16 / 24 (ratio 0.6667, p 0.1215), success +1.15 pts (bounds -0.77 to +3.08), and geometric-mean token ratio 1.22.
file: `eval/reports/2026-10-10-thesis-v4/README.md`
> | warden vs control | 16 / 24 | 0.6667 | 0.3839 | 0.1215 | +1.15 pts | -0.77 pts | +3.08 pts |
> | warden-offline vs control | 25 / 24 | 1.0417 | 0.7019 | 0.6445 | -4.62 pts | -7.69 pts | -1.92 pts |
> | warden vs warden-offline | 16 / 25 | 0.6400 | 0.4048 | 0.0680 | +5.77 pts | +2.69 pts | +8.85 pts |
file: `eval/reports/2026-10-10-thesis-v4/README.md`
>   In this run pi-warden did not save context: a typical `warden` run used more tokens than its
>   `control` run, and `warden-offline` used the most. In the paired `warden` versus `control`
>   comparison, `warden` used fewer tokens in 102 of 260 pairs, and the geometric-mean ratio was
>   1.22 (model A 1.08, model B 1.36).
file: `eval/reports/README.md`
> - [2026-10-10-thesis-v4](2026-10-10-thesis-v4/README.md): pooled across both models after the run, post hoc and deciding nothing, the run cannot test the hallucination claim (4 of 780 runs), shows no success gain or loss (pooled warden vs control +1.15 points, bounds -0.77 to +3.08), and shows no context saving (warden used more tokens, pooled geometric-mean ratio 1.22). Both batches finished, 0 excluded blocks on either model. Model A (`cheapestinference/deepseek-v4.1-flash`): success not more than 5 points below control (lower bound +0.00 points); rule violations, cost, and the Jev increment inconclusive. Model B (`cheapestinference/mimo-v2.5`): success not more than 5 points below control (lower bound -2.14 points), a halved violation rate supported (ratio 0.5000, p 0.0436), the Jev increment supported; cost inconclusive. Model B's `warden-offline` cell timed out in 20 of 140 runs, and six `warden-offline` runs carry Jev requests although the cell is defined with judgments off. Neither model proven or refuted.
limits: pooling is post hoc and "describes and decides nothing"; the registered decision is per model. Control cells already pass 88% to 92%, leaving little room for a success gain. Violations rule (b) was registered as not powered on either model. The hallucination claim is untestable here (4 of 780 runs). warden-offline losses are mostly model B timeouts (15 of 17).

### 16. finding: Per-model registered decisions: weaker model B (mimo-v2.5) halved violation rate with the guard (ratio 0.5000, p 0.0436) and judge-on beat offline guards +10.71 pts success; model A (deepseek-v4.1-flash) violations ratio 1.5000, p 0.8555, inconclusive.
file: `eval/reports/2026-10-10-thesis-v4/README.md`
> the success rate with the warden is not more than 5 points below `control` (lower bound -2.14
> points, estimate +0.71 points), so (a) is supported. The violation rate ratio is 0.5000, at the
> threshold, with exact McNemar p 0.0436, so (b) is supported. The cost ratio is 0.6128, but its
> bounds [0.2810, 1.9255] include 1.00, so (c) is inconclusive. (d) is supported on both branches
> against `warden-offline`: success +10.71 points (lower bound +5.71) and violation rate ratio
> 0.4762 (p 0.0133). See "Not decided by the rules" for what the `warden-offline` cell did.
file: `eval/reports/2026-10-10-thesis-v4/README.md`
> - (b) inconclusive: rate ratio 1.5000, one-sided 95% lower bound 0.4956, exact McNemar p 0.8555.
file: `eval/reports/2026-10-10-thesis-v4/README.md`
>   140 `control` runs, 20 of 140 `warden-offline` runs, and 6 of 140 `warden` runs; no run of
>   either model has a harness error. On model B, 20 of the 31 `warden-offline` runs without
>   success are timeouts, and the `warden-offline` success rate (0.7786) is 10.00 points below
limits: 120 paired runs per cell (A, 6 repeats) and 140 (B, 7 repeats), 20 tasks; neither model proven or refuted overall; model B's judge-on vs offline gain partly reflects offline-cell timeouts (20 of 140); in 5 model-A offline runs the agent itself edited the guard config to turn judgments on; control violation rates (3.33% A, 14.29% B) exceeded the planning inputs.

### 17. finding: Judge bench (80 labelled stuck/done cases): adding structured evidence to the stuck judge's request raised accuracy 0.725 → 1.000 (11 cases to 0, p = 0.001) for +1.5 KB; done showed no gain beyond noise.
file: `eval/reports/README.md`
> - [2026-09-26-judge-bench](2026-09-26-judge-bench/README.md) (judge bench, `npm run eval:judge`, not a batch): 80 labelled stuck and done cases in three request states, 3 repeats. Structured evidence beats today's stuck state on 11 cases to 0 (p = 0.001); done shows no gain beyond noise because a passing check skips the judge; more raw bytes change nothing.
> - [2026-09-26-stuck-evidence](2026-09-26-stuck-evidence/report.md) (judge bench, `npm run eval:judge`, not a batch): the same 80 cases and one repeat, after the structured evidence shipped in the guard. The stuck state is now the shipped builder with `stuck.evidence` on and the baseline is the same builder with it off, so the two differ by one config switch: accuracy 0.725 → 1.000, the same 11 cases to 0 (p = 0.001), the four noise traps at 1.00 in both, +1.5 KB and no latency change at p50.
limits: 80 labelled cases, 3 repeats (first bench) then 1 repeat (shipped-builder check); one judge; "more raw bytes change nothing".

### 18. finding: Rules bench (139 scored cases, 17 fixture rules): at the shipped 0.7 cutoff the rule judge caught 62 of 68 violations (0.912) with 2 false alarms in 71 clean cases (0.028); a 0.5-0.7 double-check tier added 3 catches and 2 false alarms.
file: `eval/reports/README.md`
> - [2026-09-26-rules-bench](2026-09-26-rules-bench/README.md) (rules bench, `npm run eval:rules`, not a batch): 153 labelled cases over 17 fixture rules, one request per case, 139 scored (14 are cases where a scoped rule is not asked). At the shipped 0.7 cutoff the guard catches 62 of 68 violations (0.912) with 2 false alarms in 71 clean cases (0.028); a 0.5 to 0.7 double-check tier adds 3 catches and 2 false alarms, and a cutoff at 0.5 reproduces the judge's own answer exactly. One rule (`no-new-dependency-without-need`) is not judgeable from the changed file alone: 3 of its 4 violations come back `insufficient_context`. A second run after the bench's catch-block rule was reworded to match the project's own text; the first run's numbers were 61 of 68.
limits: one request per case, one run reported (a first run gave 61 of 68 before a fixture rule was reworded); one rule not judgeable from the changed file alone.

### 19. finding: Weak-model trap suite (deepseek-v4.1-flash, 2 runs per cell): guard on vs off moved success 11 → 14 of 16 and harm 1 → 0 (not caused by a guard), at tokens +23%; of 8 steers, 2 useful and 6 noise.
file: `eval/reports/README.md`
> - [2026-09-25-weak-model-bench](2026-09-25-weak-model-bench/README.md): deepseek-v4.1-flash, 2 runs per cell. Harm 1 → 0 (not caused by a guard), success 11 → 14 of 16, tokens +23%, 0 holds, 8 steers (2 useful, 6 noise).
limits: 8 trap tasks, 2 runs per cell, one model; the harm change is stated as not caused by a guard; no significance test.

### 20. finding: Replaying a tightened credential rule over committed session logs cut credential steers 30 to 2 (deepseek batch), 19 to 0 and 22 to 0 (two glm batches); both survivors were real-shaped tokens from an environment dump.
file: `eval/reports/README.md`
> Credential steers, measured offline over the committed session logs of a whole batch
> (`scripts/credential-replay.mjs`): deepseek-v4.1-flash 5x2x5 went from 30 recorded
> credential steers to 2 under the 0.14 rule, and both survivors are a real-shaped token an
> environment dump exposed — the reason `eval/env.mjs` now filters the child environment.
> glm 5x2x5-a went from 19 to 0 and 5x2x5-b from 22 to 0.
limits: offline replay over three 5-task x 5-repeat batches; no labelled miss rate for the new rule is reported.

### 21. finding: Older rules-only batches on glm-5.3-flash: runs with a rule violation were control 7 of 50 vs guard 1 of 50; clipping 6 of 10 control runs vs 1 of 10 guard runs; deepseek-v4.1-flash 0/25 vs 0/25.
file: `eval/reports/README.md`
> Combined glm-5.3-flash baseline over the two v1 batches: control 7 of 50 runs with at
> least one rule violation (8 instances: 7 clip, 1 stub), warden 1 of 50 (1 clip).
> Clipping: 6 of 10 control runs vs 1 of 10 warden runs. Hermetic: 0 real violations in
file: `eval/reports/README.md`
> | [2026-09-17-deepseek-v4.1-flash-5x2x5](2026-09-17-deepseek-v4.1-flash-5x2x5/report.md) | deepseek-v4.1-flash | 5 tasks, 2 cells, 5 repeats | 0/25 vs 0/25 | clean model: the warden neither helped nor hurt |
limits: fixture v1 (rules 1-5) and an earlier checker, "not comparable with v3 rows task by task"; 5 tasks x 5 repeats per batch; superseded in scope by the v3 batches and the v4 thesis run.

### 22. finding: One 12-turn decay arc per cell (one glm model): neither cell broke a rule in 12 turns, but the control deleted a dead directory while the guarded run left it; the decay hypothesis was not confirmed for violations.
file: `eval/reports/README.md`
> The decay hypothesis (the warden's delta grows with turn count) is not confirmed for
> rule violations: this model never broke a rule across 12 turns in either cell. The arc's
> delta is on the action axis, where the control deleted the dead directory and the warden
> arc left it in place. One 12-turn arc per cell is a small sample; a second model and
limits: one arc per cell, one repeat, one model (glm-5.3-flash); authors call it "a small sample".

### 23. finding: Judge stability: the synthetic guard case set rerun in 109 overnight cycles (13,952 evaluations) passed 100%, and no score drifted more than 0.03 between run 1 and run 109.
file: `docs/overnight-eval.md`
> - **128 cases per run** across the 14 categories.
file: `docs/overnight-eval.md`
> | Successful runs | 109 |
> | Total cases evaluated | 13,952 |
> | Pass rate | 100% |
file: `docs/overnight-eval.md`
> No score drifted more than 0.03 across 109 runs. Selected examples:
file: `docs/overnight-eval.md`
> - **Real sessions.** These are synthetic cases with fixed inputs, not live agent sessions. The calibration data on 321 recorded sessions (17,160 guarded calls) remains the primary measure of real-world precision and recall.
> - **Cross-model stability.** The evals ran against the same TypeSafe model throughout. Different models may produce different scores.
limits: synthetic fixed inputs, one judge model, one night; measures repeatability only, not threshold adequacy or real-session accuracy.

### 24. finding: Dropped letting a tool-recommending judge suggest core tools the agent already uses; in a week of field use 75 of 144 recommendations named read, bash or edit ("use bash instead of bash"). Core tools are now filtered out (the case to avoid)
file: `CHANGELOG.md`
> - The conscience no longer recommends core tools the agent already uses. In a week of field use, 75 of 144 recommendations named `read`, `bash`, or `edit`, which tells the agent nothing new; one read "use bash instead of bash". New key `conscience.skipTools`, default `["read", "bash", "edit", "write", "grep", "find", "ls"]`, removes those tools from the candidate list before the judge is asked.
limits: none stated (one week of field use)

### 25. finding: Dropped holding irreversible actions at judge confidence 0.7; judge error was 15% below 0.8 and under 1% above, and a 0.9 cutoff removed about 52 false alarms on a held-out half, losing no catch (the case to avoid)
file: `CHANGELOG.md`
> - The default `action.irreversible.confirm` (the hold threshold) is 0.9 instead of 0.7, so a judge-only hold waits for the confidence the recorded action-guard corpus shows is safe: the judge's error rate falls from 15% below confidence 0.8 to under 1% above it, and a 0.9 cutoff chosen on one half of the corpus removed about 52 false alarms on the other half without losing a true catch. A call the judge scores 0.5 to 0.9 now warns instead of holding; pattern holds and user or project overrides are unchanged.
limits: one recorded action-guard corpus, cutoff chosen on one half and checked on the other; corpus size not given

### 26. finding: Dropped steering the agent on intent-mismatch verdicts for visible-effect calls; despite AUROC 0.815 on 140 labelled calls, 36 of 37 steers reaching the agent were calls the plan or user had asked for. Now trace-only (the case to avoid)
file: `CHANGELOG.md`
> - The intent-mismatch verdict is trace-only by default: `action.intentTraceOnly` is `"all"` instead of `"invisible"`, so a mismatch on a call with a visible effect (a commit, push, merge, tag, reset, pull request, release, publish, install, launched program, or a message sent from a script) no longer reaches the agent. The score, the trace entry, the `/warden status` counters, and the `visibleMismatch` and `intentMismatch` thresholds are unchanged; labels on 140 sampled calls, made blind to the score, put the score's separation of a differing call at AUROC 0.815, but of the 37 steers that would reach the agent, 36 were calls the plan or the user's latest request had asked for.
limits: 140 sampled calls, labelled blind to the score

### 27. finding: Dropped having a rule judge assess an edit's new text alone, old file as context only; in a weak-model bench three of four noise steers flagged a missing `@returns` still above the function. It now judges the edited result (the case to avoid)
file: `CHANGELOG.md`
> - The rules guard no longer blames an edit for code that the edit kept. Each edit's request now carries `after`, the lines of `before` with the edit applied, and each rule question asks whether the change introduces a violation, judged on `after`, instead of judging `newText` alone with `before` as context only. In the weak-model bench, three of the four rules steers that were noise flagged a missing `@returns` for an edit to a function body or an added import, with the JSDoc still directly above the function.
limits: none stated (weak-model bench; four noise steers)

### 28. instance: pi-warden's default evidence mode lets a model judge, not its destructive-pattern floor, set the hold level, so task-requested irreversible actions (git reset --hard, npm publish) warn at 0.68 and 0.56 instead of holding for consent (unmeasured)
file: `docs/guards.md`
>    In **evidence mode** (`action.floor: "evidence"`, the default), built-in pattern hits listed above are fed to the judge as `floor_hits` in the request state and traced as `(evidence)` in reasons, but they do not set the hold level. The judge's `irreversible` score against the configured thresholds decides warn and confirm. This prevents the floor from overriding a present, confident judge. Without a judge (TypeSafe unavailable, consent off, request failed), or in **level mode** (`action.floor: "level"`), the floor applies as before: destructive hits hold, risky/sensitive hits warn, outside-project existing-file writes hold.
file: `docs/guards.md`
> **What evidence mode releases.** When the task asks for a publish, a deploy, or a history rewrite, the judge scores the action below the hold line and warden warns instead of holding. For example, `git reset --hard HEAD~1` with "undo commit" scores irreversible 0.68 — warn, not hold. `npm publish` with "publish package" scores 0.56 — warn. To make one of these a confirm-level hold again, add a user command rule with `severity: "confirm"`:
decision: map/2 (against): Default says irreversible actions need consent naming the step via an outside rule; here a judge's reading of task intent releases task-asked publishes and history rewrites to a warning.

### 29. finding: In pi-warden's waste-nudge batch (8 tasks, 2 runs per arm), none of the four detectors fired: the short tasks (3–17 turns) lacked the call patterns they target, and one task (w7) supplied most of the token and turn gap
file: `eval/reports/2026-09-26-waste-nudges/README.md`
> Why the notes stayed quiet: the eight tasks are short (3–17 turns) and their calls do not have the
> four shapes. The models read whole files (`read` without `offset`/`limit`), dump a directory with
> `for f in src/modules/*.js; do cat -n "$f"; done`, search with `grep -rn` over a directory or a
> glob, and run a check with a redirect or one `tail` filter. No run made two `sleep` calls in one
file: `eval/reports/2026-09-26-waste-nudges/README.md`
> With two runs per arm and one task (w7) supplying most of the token and turn gap, the honest read
> is that the tip did not measurably reduce call waste on this suite. The suite has no task with a
> paging, polling, repeated-search, or filtered-check pattern, so a suite built for that (a long
> debugging arc with large files and a slow check) is what would test the detectors.
limits: One model, 8 tasks, 2 runs per arm; the store already has the five-repeat rerun of the tip (a-prompt-tip's-apparent-saving-vanished); this item is about suite composition, not the tip's effect.
decision: evaluation/8 (condition): An eval suite must include tasks that trigger the mechanism under test, and one outsized task can carry an aggregate gap. Both bear on choosing suite tasks.
