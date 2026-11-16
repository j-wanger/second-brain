---
name: Bin tasks by the model's own pass rate
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
Bin each question by the base model's pass@1 over 2048 samples into five quantiles. These model-relative bins predicted which strategy fit better than hand-labelled difficulty levels.

## Sources
- notes/items/arxiv-org-abs-2408-03314.md: Snell et al.; the oracle version needs ground truth, and the predicted version costs extra compute the comparison does not count

## History
- 2026-11-16 b16: created from Snell et al. on test-time compute
