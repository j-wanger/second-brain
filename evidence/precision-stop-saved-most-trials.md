---
name: Precision stopping saved most trials with little score change
kind: finding
attached_to:
  - {to: stop-repeats-on-the-decision, as: evidence+}
---
In shadow mode over nine cells of 200 items by 10 epochs, the stopping rule saved 57% to 97% of trials, mean 81%, with mean absolute score change 0.006; continuous scores saved most, binary least.

## Sources
- notes/items/arxiv-org-abs-2608-14425.md: one experimental setup; three cells were individually undecided in the equivalence meta-analysis; the paper says savings shrink with leaner designs
- notes/items/icml-cc-virtual-2026-74528.md: workshop poster of the same paper; binary scores saved 59-84%; one configuration only
- sources/repos/UKGovernmentBEIS__optstop.md: optstop RESULTS_SUMMARY.md, mean 81.1% (57.2% to 97.3%), mean |diff| 0.0062, 6/9 cells accept_null and 3/9 undecided; CI_delta 10x the package default; ranking preservation untested

## History
- 2026-11-17 b77: created from the Bayesian optimal-stopping paper
- 2026-11-17 b77: Sources line from the ICML workshop poster note on the same paper
- 2026-11-17 b107: Sources line from the optstop repo
