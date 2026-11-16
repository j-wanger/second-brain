---
name: Store the trial count per task, not from the global setting
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Store each task's trial count n with its results instead of taking it from the global trial setting. If one trial of one task crashes, that task's n is wrong and its pass^k is biased low.

## Sources
- notes/items/arxiv-org-abs-2406-12045.md: found by reading tau-bench run.py, which takes num_trials globally; not reported in the paper

## History
- 2026-11-16 b13: created from tau-bench
