---
name: A hang watchdog fails one test instead of the whole budget
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Wrap each test in a watchdog that kills its child process tree after a timeout, so a hang fails that one test instead of consuming the whole evaluation budget.

## Sources
- notes/items/arxiv-org-abs-2610-13065.md: eval/pytest_watchdog.py

## History
- 2026-11-16 b34: created from the TestSuiteBench paper
