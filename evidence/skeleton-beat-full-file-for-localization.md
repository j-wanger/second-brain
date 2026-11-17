---
name: File skeletons localized better and cheaper than full files
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
For localizing an edit, file skeletons beat complete file content on accuracy (58.3% against 53.7% containing the ground truth) and cost ($0.02 against $0.15); skipping the skeleton step was worse (47.0% at $0.18).

## Sources
- notes/items/arxiv-org-abs-2407-01489.md: section 5.2; large Python repos

## History
- 2026-11-16 b49: created from Agentless
