---
name: Fit a decay curve to the attempt at which each task first passes
kind: technique
attached_to:
  - {to: count-feedback-rounds, as: technique}
---
Record the attempt at which each task is first solved, fit an exponential decay to the share solved per attempt, and take the attempt where a chosen share of effectiveness is lost as the stop or reset point.

## Sources
- notes/items/arxiv-org-abs-2506-18403.md: Debugging Decay Index, E(t) = E0 e^(-lambda t), with R-squared reported per model

## History
- 2026-11-16 b50: created from the Debugging Decay Index paper
