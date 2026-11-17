---
name: Fork a run at a compaction boundary into full history and summary only
kind: technique
attached_to:
  - {to: compaction-carries-the-next-action, as: technique}
---
Freeze a run's history and working-tree snapshot, then continue once with full history and once with only the summary, same step budget, judged by the repo's tests; label each cell preserved, damaged, rescued or unsolved.

## Sources
- notes/items/arxiv-org-abs-2610-31710.md: Compact-Bench Task Preservation track, harness/e1_runner.py; stable damage needs failure in 2 of 3 runs

## History
- 2026-11-16 b59: created from Compact-Bench
