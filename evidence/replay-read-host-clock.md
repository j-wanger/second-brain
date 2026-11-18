---
name: A replay read the host clock, and a date rule changed its behaviour
kind: finding
attached_to:
  - {to: bound-eval-sandbox-by-information, as: evidence+}
---
Replay clones read the host clock, so old deadlines looked close and an unrelated focus-guard skill made the agent decline 7 of 30 runs; the released replay script shifts dates to remove it.

## Sources
- notes/items/arxiv-org-abs-2610-32578.md: single case; the date leak came from the environment, not the task
- sources/repos/avtak__divan.md: replay.py's default shifts every date in the clone's deadlines file forward by the days since the base commit; the libfaketime option is stated as unverified

## History
- 2026-11-16 b43: created from Lessons Outlive Their Failures
- 2026-11-17 b115: Sources line from the divan repo study; statement unchanged
