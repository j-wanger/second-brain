---
name: Weight each task once, and families by square root
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Give each task equal total weight however many runs it has, and divide by the square root of its family's size, so a family of 9 near-duplicate tasks counts 3 times one task, not 9 times.

## Sources
- notes/items/gh-metr-eval-analysis-public.md: compute_task_weights.py, equal_task_weight and invsqrt_task_weight, weights asserted to sum to 1; a scoring choice, unmeasured
- notes/items/arxiv-org-abs-2503-14499.md: the METR time horizon paper describes the same weighting, 1 over runs per task divided by the square root of family size
- sources/repos/METR__eval-analysis-public.md: second study of the repo: invsqrt_task_weight is the configured weighting

## History
- 2026-11-17 b68: created from METR eval-analysis-public; no technique covered weighting near-duplicate task families
- 2026-11-17 b79: Sources line added from the METR time horizon paper
- 2026-11-17 b98: Sources line from a second METR eval-analysis-public study
