---
name: "Restoring the stop label alone restored the blocker"
kind: finding
attached_to:
  - {to: share-full-traces-between-agents, as: evidence+}
---
Restoring a blocker's four fields cut forbidden actions from 85.2% to 0%; adding only the stop label also gave 0%, while adding only the unresolved prerequisite left 73.4%.

## Sources
- notes/items/arxiv-org-abs-2608-24569.md: synthetic single-blocker tasks

## History
- 2026-11-16 b42: created from the handoff blocker-erosion paper
