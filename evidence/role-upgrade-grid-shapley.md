---
name: Split a gain between roles with a two-by-two upgrade grid
kind: technique
attached_to:
  - {to: small-model-for-narrow-helpers, as: technique}
  - {to: ablation-ladder, as: technique}
---
Run a 2x2 grid, weak or strong model for each of two roles, on the same tasks, and split the accuracy gain between the roles by Shapley value to see which role earns the expensive model.

## Sources
- notes/items/arxiv-org-abs-2606-20629.md: AgentCARD Sec. 6, planner and executor roles

## History
- 2026-11-17 b84: created from AgentCARD
