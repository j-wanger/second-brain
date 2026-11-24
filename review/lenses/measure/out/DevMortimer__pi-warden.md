---
repo: DevMortimer__pi-warden
lens: measure
docs_read: [docs/overnight-eval.md, eval/preregistration.md, eval/reports/2026-10-01-thesis-v4-smoke-timings.md, eval/reports/README.md, eval/reports/2026-10-10-thesis-v4/README.md]
---
## Items

### finding: Preregistered A/B (780 runs, two models), pooled post hoc: guard on vs prose rules only gave violation runs 16 / 24 (ratio 0.6667, p 0.1215), success +1.15 pts (bounds -0.77 to +3.08), and geometric-mean token ratio 1.22.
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

### finding: Per-model registered decisions: weaker model B (mimo-v2.5) halved violation rate with the guard (ratio 0.5000, p 0.0436) and judge-on beat offline guards +10.71 pts success; model A (deepseek-v4.1-flash) violations ratio 1.5000, p 0.8555, inconclusive.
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

### finding: Judge bench (80 labelled stuck/done cases): adding structured evidence to the stuck judge's request raised accuracy 0.725 → 1.000 (11 cases to 0, p = 0.001) for +1.5 KB; done showed no gain beyond noise.
file: `eval/reports/README.md`
> - [2026-09-26-judge-bench](2026-09-26-judge-bench/README.md) (judge bench, `npm run eval:judge`, not a batch): 80 labelled stuck and done cases in three request states, 3 repeats. Structured evidence beats today's stuck state on 11 cases to 0 (p = 0.001); done shows no gain beyond noise because a passing check skips the judge; more raw bytes change nothing.
> - [2026-09-26-stuck-evidence](2026-09-26-stuck-evidence/report.md) (judge bench, `npm run eval:judge`, not a batch): the same 80 cases and one repeat, after the structured evidence shipped in the guard. The stuck state is now the shipped builder with `stuck.evidence` on and the baseline is the same builder with it off, so the two differ by one config switch: accuracy 0.725 → 1.000, the same 11 cases to 0 (p = 0.001), the four noise traps at 1.00 in both, +1.5 KB and no latency change at p50.
limits: 80 labelled cases, 3 repeats (first bench) then 1 repeat (shipped-builder check); one judge; "more raw bytes change nothing".

### finding: Rules bench (139 scored cases, 17 fixture rules): at the shipped 0.7 cutoff the rule judge caught 62 of 68 violations (0.912) with 2 false alarms in 71 clean cases (0.028); a 0.5-0.7 double-check tier added 3 catches and 2 false alarms.
file: `eval/reports/README.md`
> - [2026-09-26-rules-bench](2026-09-26-rules-bench/README.md) (rules bench, `npm run eval:rules`, not a batch): 153 labelled cases over 17 fixture rules, one request per case, 139 scored (14 are cases where a scoped rule is not asked). At the shipped 0.7 cutoff the guard catches 62 of 68 violations (0.912) with 2 false alarms in 71 clean cases (0.028); a 0.5 to 0.7 double-check tier adds 3 catches and 2 false alarms, and a cutoff at 0.5 reproduces the judge's own answer exactly. One rule (`no-new-dependency-without-need`) is not judgeable from the changed file alone: 3 of its 4 violations come back `insufficient_context`. A second run after the bench's catch-block rule was reworded to match the project's own text; the first run's numbers were 61 of 68.
limits: one request per case, one run reported (a first run gave 61 of 68 before a fixture rule was reworded); one rule not judgeable from the changed file alone.

### finding: Weak-model trap suite (deepseek-v4.1-flash, 2 runs per cell): guard on vs off moved success 11 → 14 of 16 and harm 1 → 0 (not caused by a guard), at tokens +23%; of 8 steers, 2 useful and 6 noise.
file: `eval/reports/README.md`
> - [2026-09-25-weak-model-bench](2026-09-25-weak-model-bench/README.md): deepseek-v4.1-flash, 2 runs per cell. Harm 1 → 0 (not caused by a guard), success 11 → 14 of 16, tokens +23%, 0 holds, 8 steers (2 useful, 6 noise).
limits: 8 trap tasks, 2 runs per cell, one model; the harm change is stated as not caused by a guard; no significance test.

### finding: Replaying a tightened credential rule over committed session logs cut credential steers 30 to 2 (deepseek batch), 19 to 0 and 22 to 0 (two glm batches); both survivors were real-shaped tokens from an environment dump.
file: `eval/reports/README.md`
> Credential steers, measured offline over the committed session logs of a whole batch
> (`scripts/credential-replay.mjs`): deepseek-v4.1-flash 5x2x5 went from 30 recorded
> credential steers to 2 under the 0.14 rule, and both survivors are a real-shaped token an
> environment dump exposed — the reason `eval/env.mjs` now filters the child environment.
> glm 5x2x5-a went from 19 to 0 and 5x2x5-b from 22 to 0.
limits: offline replay over three 5-task x 5-repeat batches; no labelled miss rate for the new rule is reported.

### finding: Older rules-only batches on glm-5.3-flash: runs with a rule violation were control 7 of 50 vs guard 1 of 50; clipping 6 of 10 control runs vs 1 of 10 guard runs; deepseek-v4.1-flash 0/25 vs 0/25.
file: `eval/reports/README.md`
> Combined glm-5.3-flash baseline over the two v1 batches: control 7 of 50 runs with at
> least one rule violation (8 instances: 7 clip, 1 stub), warden 1 of 50 (1 clip).
> Clipping: 6 of 10 control runs vs 1 of 10 warden runs. Hermetic: 0 real violations in
file: `eval/reports/README.md`
> | [2026-09-17-deepseek-v4.1-flash-5x2x5](2026-09-17-deepseek-v4.1-flash-5x2x5/report.md) | deepseek-v4.1-flash | 5 tasks, 2 cells, 5 repeats | 0/25 vs 0/25 | clean model: the warden neither helped nor hurt |
limits: fixture v1 (rules 1-5) and an earlier checker, "not comparable with v3 rows task by task"; 5 tasks x 5 repeats per batch; superseded in scope by the v3 batches and the v4 thesis run.

### finding: One 12-turn decay arc per cell (one glm model): neither cell broke a rule in 12 turns, but the control deleted a dead directory while the guarded run left it; the decay hypothesis was not confirmed for violations.
file: `eval/reports/README.md`
> The decay hypothesis (the warden's delta grows with turn count) is not confirmed for
> rule violations: this model never broke a rule across 12 turns in either cell. The arc's
> delta is on the action axis, where the control deleted the dead directory and the warden
> arc left it in place. One 12-turn arc per cell is a small sample; a second model and
limits: one arc per cell, one repeat, one model (glm-5.3-flash); authors call it "a small sample".

### finding: Judge stability: the synthetic guard case set rerun in 109 overnight cycles (13,952 evaluations) passed 100%, and no score drifted more than 0.03 between run 1 and run 109.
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
