---
name: Count a score only under a cost and time cap, instead of a weighted utility
kind: technique
attached_to:
  - {to: no-weighted-composite-score, as: technique}
---
Instead of weighting score, cost and time into one utility, return the score only if cost and time stay under fixed caps and no timeout occurred, else zero. There are no weights to tune.

## Sources
- notes/items/arxiv-org-abs-2504-15228.md: SICA's released BenchmarkScore.utility() returns the score if cost is at most $3, time at most 300 s and no timeout, else 0

## History
- 2026-11-16 b67: created from the SICA paper
