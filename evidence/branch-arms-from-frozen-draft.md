---
name: Branch every arm from one frozen upstream artifact
kind: technique
attached_to:
  - {to: fork-state-per-stage, as: technique}
---
To measure a downstream stage such as a reviewer, freeze the upstream draft by digest and branch every arm from that same artifact, instead of letting each arm sample its own draft.

## Sources
- notes/items/arxiv-org-abs-2607-21656.md: the planned follow-up in the repo's SCOPE.md; each arm sampled its own draft in the paper
- notes/items/arxiv-org-abs-2608-00947.md: Claim Plane froze the planner's declarations once, varied only coder seeds, clustered the bootstrap by task and hashed every input and output into a manifest

## History
- 2026-11-17 b84: created from the cross-model code review paper
- 2026-11-17 b84: Sources line from Claim Plane
