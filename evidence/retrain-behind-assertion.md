---
name: Deploy a retrained model only if a fixed assertion holds
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Retrain the selection model on a schedule behind a fixed assertion, such as selection rate below 0.3 at test recall 0.9; a failed assertion notifies a person instead of deploying.

## Sources
- notes/items/arxiv-org-abs-1810-05286.md: weekly retrain, Section IV-D

## History
- 2026-11-16 b32: created from Predictive Test Selection
