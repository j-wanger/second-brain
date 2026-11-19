---
name: Roll out with a guard metric watched beside the goal metric
kind: technique
attached_to:
  - {to: obligations-before-prohibitions, as: technique}
  - {to: stage-harness-change-live, as: technique}
---
Roll a feature out to the whole population while monitoring safety metrics, such as time in review, beside the goal metric, and roll back on regression.

## Sources
- notes/items/arxiv-org-abs-2507-13499.md: MetaMateCR post-trial rollouts, section VII

## History
- 2026-11-16 b50: created from MetaMateCR
- 2026-11-19 b168: attached to stage-harness-change-live as technique (promotion pass): rollout watched on a guard metric and rolled back on regression
