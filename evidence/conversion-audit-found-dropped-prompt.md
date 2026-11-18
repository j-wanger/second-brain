---
name: Comparing converted datasets side by side found conversion defects
kind: finding
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: evidence+}
---
A manual audit comparing each converted trajectory dataset with three similar ones found real conversion defects, such as a dropped system prompt.

## Sources
- notes/items/arxiv-org-abs-2510-24702.md: the repo's cross-dataset consistency audit
- sources/repos/neulab__agent-data-protocol.md: CROSS_DATASET_CONSISTENCY_AUDIT.md, 56 datasets each compared with three similar ones; also found tool definitions with no structured tool calls

## History
- 2026-11-17 b76: created from the Agent Data Protocol paper
- 2026-11-18 b144: Sources line added from the Agent Data Protocol repo audit
