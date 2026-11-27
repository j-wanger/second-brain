---
name: "Execute the correct action each step to measure conditional decisions"
kind: technique
attached_to:
  - {to: fork-state-per-stage, as: technique}
---
In a multi-step evaluation, executing the correct action at each step measures each step's decisions given correct state. It does not measure whole-task success, recovery or propagation of earlier mistakes.

## Sources
- notes/items/arxiv-org-abs-2602-20426.md: Trace-Free+ section 4.1, step-wise teacher forcing with ground-truth scoring and no model judge

## History
- 2026-11-17 b80: created from Trace-Free+
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/7 (sources/owner/2026-11-27-walkthrough-evaluation-7-attribution-and-cost.md; review/evaluation-7-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
