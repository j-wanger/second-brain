---
name: Compare conditions within one judge, not score levels across judges
aliases: [judge-conditional levels, second-judge rescore]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations: []
---
Model judges agree more on which condition is better than on score levels. Compare conditions under one fixed judge, never levels across judges, and re-score a headline gain under a second judge before trusting its size.

## Implementations
- sources/repos/kruthof__driftbench.md: runs are scored under two common judges, and know-but-violate levels and the model ranking are reported as judge-conditional
- notes/items/arxiv-org-abs-2611-02566.md: strategy comparisons are paired by instance within each of three judges, which agree on direction but not level

## History
- 2026-11-19 b169: created by the catch-all consolidation of check-the-scoring-instrument (review/consolidate/check-the-scoring-instrument.json): three independent sources show judge choice moving levels, not the compared effect; admission rechecked
