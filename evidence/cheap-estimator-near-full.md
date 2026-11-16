---
name: Randomizing more sources made a cheap estimate match the full one
kind: finding
attached_to:
  - {to: vary-noise-sources-across-repeats, as: evidence+}
---
With every source except hyperparameter search randomized across runs, a cheap estimator came close to the full one at 51 times less compute: 21 against 1070 hours at k=100.

## Sources
- notes/items/arxiv-org-abs-2103-03098.md: Bouthillier et al., Sec. 3.2

## History
- 2026-11-16 b25: created from Accounting for Variance in ML Benchmarks
