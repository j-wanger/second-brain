---
name: "Repeats that share a fixed noise source stop helping"
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
cap_exempt: "2026-11-18 set on main: demoted idea vary-noise-sources-across-repeats, its lines kept verbatim"
---
Holding a noise source fixed across runs, such as one data split, one seed or one cached baseline run, correlates them, so their average stops improving with more runs. Vary every source you can across repeats.

## Sources

- notes/items/arxiv-org-abs-2103-03098.md: re-run the baseline each round beside the variants instead of reusing its cached results (the note's inference, unmeasured)
- notes/items/arxiv-org-abs-2603-25764.md: per-task outcomes are bimodal, so more distinct tasks buy more statistical power than more repeats of the same tasks (inferred)
- sources/repos/ElliotXinqiWang__PBTbench.md: prompt wording is varied with paraphrase variants of each prompt as a sensitivity check, beside three runs per agent (unmeasured)
- sources/repos/appier-research__structure-gen.md: each format is evaluated across 9 prompt variants, since a single written prompt would have been biased towards the best-performing format (unmeasured)
- notes/items/arxiv-org-abs-2103-03098.md: Bouthillier et al., Eq. 7: a fixed source gives estimator variance a floor of rho times the per-run variance; randomizing more sources lowers rho
- notes/items/arxiv-org-abs-2408-02442.md: a result measured under one prompt wording is one draw; test a winner under at least two wordings before promoting it (the note's inference)
- sources/repos/DreamFallenFlowers__OpenRQGM.md: a coding adapter cached one solution per node and counted repeated deterministic test results as separate evidence, so its best-belief was not a valid estimate (the case to avoid)
## History
- 2026-11-18 c: demoted from idea vary-noise-sources-across-repeats: owner accepted in chat 2026-11-18 (consolidation, governing-level test)
