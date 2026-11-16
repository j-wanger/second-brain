---
name: Freeze evaluators within an epoch, change them at spaced checkpoints
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Keep evaluators, workspaces and scoring frozen inside an epoch and compare only within it; change them only at checkpoints spaced exponentially, so total re-scoring stays linear in budget.

## Sources
- notes/items/arxiv-org-abs-2606-26294.md: Red Queen Gödel Machine Sec. 3.2 and B.3; provider model updates weaken the frozen-epoch assumption

## History
- 2026-11-16 b17: created from the Red Queen Gödel Machine
