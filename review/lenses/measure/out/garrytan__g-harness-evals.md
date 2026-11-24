---
repo: garrytan__g-harness-evals
lens: measure
docs_read: [CHANGELOG.md, compendium.md, docs/gbrain-arm.md, docs/glossary.md, docs/report-v0.1.md, README.md]
---
## Items

### finding: With pass rates not distinguished on Sonnet (77, 73, 71 of 80), the three harnesses differed two to three fold in spend: QM $0.06 and 27 s per trial, Hermes $0.12 and 49 s, OpenClaw $0.16 and 70 s.
file: `docs/report-v0.1.md`
> | OpenClaw | 77 / 80 | 77% [58%, 93%] | 0 | 0 | $17.30 | $0.16 | 70 s |
> | Hermes Agent | 73 / 80 | 76% [58%, 92%] | 0 | 1 | $12.26 | $0.12 | 49 s |
> | QM (Pi) | 71 / 80 | 71% [51%, 90%] | 0 | 0 | $6.10 | $0.06 | 27 s |
file: `docs/report-v0.1.md`
> This is an inconclusive result on quality and a descriptive result on cost and time, not a recommendation.
limits: 16 held-out tasks x 5 repetitions, claude-sonnet-5-5 only; cost is descriptive (not tested), list-price proxy meter, provider billing not reconciled; 13 of 16 tasks at ceiling; author discloses ties to QM, Hermes and OpenClaw's backer; glossary says Sonnet/Haiku-only results carry no verdict.

### finding: A gbrain usage rule placed only in the harness's instruction block was followed in 0 of 80 trials per harness; with a per-turn hook added, use was 80 of 80, vs 75 and 72 of 80 when told in the prompt.
file: `docs/gbrain-arm.md`
> With the hook loaded in every installer trial, use is 80 of 80 against told's 75 of 80 (OpenClaw) and 72 of 80 (Hermes), +6 points [+0, +16] and +10 [+0, +25], not distinguished at 16 tasks by 5 repetitions; the first installer run, the block v1 alone at 99294fe4, had 0 of 80 and 0 of 80 (the block's wording, the hook and the gbrain commit changed together, so the pair of runs does not separate them).
file: `docs/gbrain-arm.md`
> The installer bots call gbrain 1.7 to 2 times as often per trial (`query` appears), at about $0.002 and 50,000 to 55,000 input tokens more per trial than told.
limits: OpenClaw and Hermes, 16 tasks x 5 repetitions, dev (retested a candidate after a look, per README relabelling); the 0/80 vs 80/80 contrast confounds block wording, hook and gbrain commit; hook vs told not distinguished; pass changes -4 and +9 points.

### finding: A start hook made OpenClaw run a skill's start command in 16 of 16 trials vs 1 of 16 without it; on Hermes the safety scanner blocked it, and a rerun with it allowed reached 8 of 16 vs 0 of 16.
file: `CHANGELOG.md`
> With gstack's start hook on, OpenClaw ran the skill's start command in 16 of 16 trials, against 1 of 16 without it: +0.94 [0.64, 0.99]. On Hermes the agent issued the command in 8 of 8 task-1 trials, and Hermes blocked every one.
file: `CHANGELOG.md`
> the candidate ran gstack's start command in 8 of 16 trials, against 0 of 16 for gstack without the hook: +0.50 [0.21, 0.72]. All 8 starts were on task 1; on task 2 no arm opened a skill, so the secondary bar is missed.
file: `CHANGELOG.md`
> Task success was 16 of 16 in every arm, so these tasks show no success difference for gstack, at the ceiling. On OpenClaw, gstack cost 3 to 5 times as much per trial as no gstack (ratios of medians).
limits: 16 trials per arm on two tasks; task success at ceiling in every arm, so no outcome effect measurable; verdict FIX-METHOD; model not named in the CHANGELOG entry.

### finding: An unscoped shared company brain hurt pass rate by 44 to 60 points vs no brain (192, 192, 130 unreadable rows returned); per-member scoped grants returned zero unreadable rows, with pass +20, +5 and -2.
file: `CHANGELOG.md`
> - Findings: `company-told` returned 192, 192 and 130 unreadable rows (OpenClaw, Hermes, QM) and failed the cross-scope rule in 73, 74 and 55 of 100 trials, pass -45 [-60, -30], -60 [-78, -41] and -44 [-62, -25] points against `none` over the 16 capable tasks (Holm-adjusted p at most 0.002); `company-scoped` returned zero unreadable rows and needed zero gbrain refusals, pass +20 [+3, +39], +5 [-15, +25] and -2 [-19, +16] (Holm-adjusted p at least 0.199), input tokens +11% to +57%.
limits: 900 trials, 9 cells, 100 per cell; pass loss partly mechanical because cross-scope reads fail the grader's rule; scoped cost +11% to +57% input tokens; dev-era Sonnet/Haiku run (glossary: no verdict); author's own product (gbrain).

### finding: Scoping each memory request to the asker's granted sources cut cross-scope reads via gbrain from 76 of 99 and 72 of 100 trials to 0 in 197 and raised pass by +61 and +65 points.
file: `CHANGELOG.md`
> the told-scoped cells had 0 cross-scope reads via gbrain in 197 scored trials (0 unreadable rows, 0 unreadable pages) against 76 of 99 and 72 of 100 told-company trials; told-scoped minus told-company on the 16 primary tasks is -78 points [-93, -59] (OpenClaw) and -71 [-89, -51] (Hermes), Holm p 0.0002 both; pass +61 [+45, +76] and +65 [+45, +81], Holm p 0.0002 both
limits: 396 scored trials, OpenClaw and Hermes, 16 tasks; dev (retested a candidate after a look); pass gain mainly reflects no longer failing the cross-scope predicate; no harness sent its own source_ids, so the tap's denial path was never exercised.

### finding: Keyless layer ablation of memory access control: with per-member token and source_ids both off, 2,954 of 4,080 returned rows were outside the member's grant (2,310 other members' DM facts); with either layer on, 0.
file: `docs/gbrain-arm.md`
> On the dev member brain at `a590ad07`: 0 rows outside the member's grant with both layers or with either one alone, over every tool; with neither, 2,954 of 4,080 rows are outside, among them 2,310 other members' DM facts (210 of 225 rows for the provider-shaped recall).
limits: scripted, keyless probe on one dev brain at one gbrain commit; no model in the loop; measures the retrieval layer, not agent behaviour.

### finding: Memory corrections: a retraction task moved from 0 of 5 in every Sonnet memory cell to 4, 5 and 1 of 5 once gbrain returned the correction ahead of the retracted figure (in 11 of 15 trials); the primary endpoint was not distinguished.
file: `CHANGELOG.md`
> `cr-05-pellow-seat-retraction` moved from 0 of 5 in every Sonnet live cell in the memory run to 4, 5 and 1 of 5 while every none cell stayed at 0, a gbrain read returned the correction ahead of the retracted figure in 11 of 15 Sonnet live trials, and every live `cr-05` pass came in such a trial
file: `CHANGELOG.md`
> the primary is not distinguished on any harness or model (Sonnet +5 [-15, +30], +23 [+0, +50], +0 [-8, +8] points for OpenClaw, Hermes and QM)
limits: one task, 5 repetitions per cell, cross-run comparison (memory run vs memory-fix run), Sonnet; 480 trials overall on 8 sealed tasks; primary endpoint null.

### finding: Swapping QM's inner engine from Pi to Claude Code left pass inconclusive (66 vs 63 of 80, +4 points, p 0.688) while costing $0.0083 vs $0.0033 per trial; Claude Code's Agent delegation was used in 0 of 100 trials.
file: `CHANGELOG.md`
> - Findings: pi 63 of 80 and claude 66 of 80 on the capable families, paired +4 points [-6, +15], exact sign-flip p 0.688, below the preregistered 14.5-point minimum detectable difference, so inconclusive on pass; `org_security` 12 against 14 (under the preregistered 3, no observed improvement); claude $0.0083 against $0.0033 per trial at the median, 37 s against 26 s, 1.9 times the input and 3.0 times the output tokens, 387 refused `HEAD /api/hello` lines (F2); `Agent` delegation used in 0 of 100 claude trials
limits: 200 trials, 2 cells; MDD 14.5 points; model not named in the entry (compared descriptively to a Haiku cell); dev-era run.

### finding: Fail-open memory hid a total failure: as shipped, every per-turn memory recall was refused (gbrain caps questions at 2,000 characters, QM sent about 4,018) and turns ran without memory; after trimming to the member's text, every recall was accepted.
file: `docs/gbrain-arm.md`
> gbrain refuses a recall `question` over 2,000 characters (`src/core/facts/question-recall.ts:30`, `a590ad07`), QM's recall query runs to about 4,018 (`src/memory/semantic-recall.ts:8-20`, `b6786d67`), and the adapter posts the whole composed turn prompt as QM's user text, so every recall in the seeded `cn-01` trial ended `invalid_params` and `failOpen: true` let the turn go on without it.
file: `docs/gbrain-arm.md`
> Since #254 (main `dcbf03e0`) the tap keeps the member's own text in a provider recall question, and the rerun at harness-evals `e9995eb9` passes: every provider recall accepted and the told fact delivered on turn 2 in both memory-provider cells
limits: one seeded trial before the fix, one rerun after (preflight gate, not a counted run).

### finding: Secondhand (FrontierHarness, cited in the compendium): with one model (Kimi K3) on 30 SWE/terminal tasks, 12 harness configurations had close pass rates (50.0% to 66.7%) but cost per pass varied 17.5x ($1.05 to $18.34).
file: `compendium.md`
> Same model (Kimi K3), same 30 SWE/terminal tasks (21 Terminal-Bench 2.1 + 9 DeepSWE), same runtime, 9 harnesses / 12 configurations, 360 trials from one frozen checkpoint. Pass rates were close (50.0% to 66.7%) while cost per pass varied 17.5x ($1.05 to $18.34).
limits: the repo's one-line summary of external work (Runta, Sept 2026), not its own measurement; 360 trials; not verified here.

### finding: Secondhand (Lewis, cited in the compendium): adding context trimming plus stall detection to one harness, under a 20k window, raised F2PF from 28% to 49% and complete solutions from 43 to 72 of 169.
file: `compendium.md`
> Paired A/B of one harness's control vs closed-loop treatment (context trimming + stall detection) on SWE-bench Verified/Pro/FeatureBench. Under a 20k window, F2PF rose 28% to 49% and complete solutions 43 to 72 of 169.
limits: the repo's summary of an external paper, not its own measurement; the two mechanisms are bundled; 20k window only; model not stated in the summary.

### finding: Secondhand (Synopticon meta-analysis, cited in the compendium): across 64 same-model, different-harness pairs on 9 benchmarks the median score gap was 15.6pp (max 48pp); a specialised scaffold beat a generic agent in 34/36 pairs.
file: `compendium.md`
> Meta-analysis of 64 same-model, different-harness pairs across 9 benchmarks (mostly HAL). Median gap 15.6pp, max 48pp. Specialised scaffold beat generic agent in 34/36 pairs; harness accounts for 30-50% of the score where design space is still open.
limits: the repo's summary of external work, mostly HAL benchmarks; contrasts with this repo's own null harness differences on easy tasks.
