---
name: Detect regressions as a diff of passing test sets
kind: technique
attached_to:
  - {to: score-final-state, as: technique}
---
Rerun the suite at each snapshot and record newly failed = tests passing at the previous snapshot minus tests passing now, so work that was right once and later broken is counted.

## Sources
- notes/items/arxiv-org-abs-2608-00267.md: LoopsBench regression_harness.py, observation_history.jsonl; snapshots run in a second container when the diff grows past a threshold; no re-run before counting, so a flapping test counts twice

## History
- 2026-11-16 b13: created from LoopsBench
