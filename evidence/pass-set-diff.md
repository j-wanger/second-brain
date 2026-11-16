---
name: Detect regressions as a diff of passing test sets
kind: technique
attached_to:
  - {to: score-final-state, as: technique}
---
Rerun the suite at each snapshot and record newly failed = tests passing at the previous snapshot minus tests passing now, so work that was right once and later broken is counted.

## Sources
- notes/items/arxiv-org-abs-2608-00267.md: LoopsBench regression_harness.py, observation_history.jsonl; snapshots run in a second container when the diff grows past a threshold; no re-run before counting, so a flapping test counts twice
- notes/items/gh-china-qijizhifeng-agentic-harness-engineering.md: the AHE repo keeps a 9-state per-task transition matrix between iterations and labels tasks stable pass, stable fail or unstable after 3+ iterations

## History
- 2026-11-16 b13: created from LoopsBench
- 2026-11-16 b21: Sources line from the AHE repo; statement unchanged
