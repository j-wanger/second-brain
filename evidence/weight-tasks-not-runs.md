---
name: Weight each task once, and families by square root
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Give each task equal total weight however many runs it has, and divide by the square root of its family's size, so a family of 9 near-duplicate tasks counts 3 times one task, not 9 times.

## Sources
- notes/items/gh-metr-eval-analysis-public.md: compute_task_weights.py, equal_task_weight and invsqrt_task_weight, weights asserted to sum to 1; a scoring choice, unmeasured

## History
- 2026-11-17 b68: created from METR eval-analysis-public; no technique covered weighting near-duplicate task families
