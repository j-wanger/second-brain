---
name: "One team rolled out with a guard metric watched beside the goal metric"
kind: technique
attached_to:
  - {to: obligations-before-prohibitions, as: technique}
  - {to: stage-harness-change-live, as: technique}
---
One team rolled a feature out to the whole population after trials, monitoring safety metrics beside its goal metric, with rollback on regression.

## Sources
- notes/items/arxiv-org-abs-2507-13499.md: MetaMateCR post-trial rollouts, section VII

## History
- 2026-11-16 b50: created from MetaMateCR
- 2026-11-19 b168: attached to stage-harness-change-live as technique (promotion pass): rollout watched on a guard metric and rolled back on regression
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/7 (sources/owner/2026-11-27-walkthrough-improving-the-harness-7-rollout-and-recovery.md; review/improving-the-harness-7-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
