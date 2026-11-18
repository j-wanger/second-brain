---
name: Repeats that share a fixed noise source stop helping
aliases: [correlated repeats, estimator variance floor, randomize more sources]
kind: principle
parent: small-gaps-need-intervals
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: judge-eval-by-signal-to-noise, type: supports, why: "lowering the floor on a repeated estimate lowers the rerun noise that ratio divides by"}
status: dropped
demoted_to: vary-noise-sources-across-repeats
---
Applied to repeats: holding a noise source fixed across runs, such as one data split, one seed or one cached baseline run, correlates them, so their average stops improving with more runs. Vary every source you can across repeats.

## Implementations
- notes/items/arxiv-org-abs-2103-03098.md: Bouthillier et al., Eq. 7: a fixed source gives estimator variance a floor of rho times the per-run variance; randomizing more sources lowers rho
- notes/items/arxiv-org-abs-2103-03098.md: re-run the baseline each round beside the variants instead of reusing its cached results (the note's inference, unmeasured)
- notes/items/arxiv-org-abs-2408-02442.md: a result measured under one prompt wording is one draw; test a winner under at least two wordings before promoting it (the note's inference)
- notes/items/arxiv-org-abs-2603-25764.md: per-task outcomes are bimodal, so more distinct tasks buy more statistical power than more repeats of the same tasks (inferred)
- sources/repos/DreamFallenFlowers__OpenRQGM.md: a coding adapter cached one solution per node and counted repeated deterministic test results as separate evidence, so its best-belief was not a valid estimate (the case to avoid)
- sources/repos/ElliotXinqiWang__PBTbench.md: prompt wording is varied with paraphrase variants of each prompt as a sensitivity check, beside three runs per agent (unmeasured)
- sources/repos/appier-research__structure-gen.md: each format is evaluated across 9 prompt variants, since a single written prompt would have been biased towards the best-performing format (unmeasured)

## History
- 2026-11-16 b25: created from Accounting for Variance in ML Benchmarks as a child of small-gaps-need-intervals (adds: repeats help only when the noise sources vary across them); cheap-estimator-near-full and fresh-seed-per-pair attached
- 2026-11-16 b32: fixed-per-agent-test-sample (technique) attached from the C compiler post; statement unchanged
- 2026-11-16 b32: refined with "Let Me Speak Freely?"; wording-moved-scores-more-than-format (evidence+) attached; statement unchanged
- 2026-11-16 b39: flake-independence-model-overshot (evidence+) attached from the flaky-test cost case study; statement unchanged
- 2026-11-16 b43: evidence attached from Lam et al. 2020 (flaky-test reruns); statement unchanged
- 2026-11-16 b65: refined with the silent semantic failures preprint; statement unchanged
- 2026-11-17 f-b65: one-model-wrong-patches-alike attached as evidence+ (verifier b65, log 10009); statement unchanged
- 2026-11-17 b92: refined with the OpenRQGM repo study; statement unchanged
- 2026-11-17 b92: refined with the PBT-Bench repo study; statement unchanged
- 2026-11-17 b114: Implementations line from the structure-gen repo; statement unchanged
- 2026-11-18 c: demoted to technique vary-noise-sources-across-repeats on small-gaps-need-intervals: owner accepted in chat 2026-11-18 (consolidation, governing-level test)
