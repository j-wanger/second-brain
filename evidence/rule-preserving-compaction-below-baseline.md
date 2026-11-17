---
name: One rule-preserving compactor instruction beat the full-context baseline
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
Of ten compaction strategies, only pi's compaction plus one rule-preserving custom instruction violated below the full-context baseline (9.0% against 11.9%).

## Sources
- notes/items/arxiv-org-abs-2611-03223.md: ARCBench "Pi + RP"; 17 cases, k=3, flash-tier models

## History
- 2026-11-16 b59: created from ARCBench
