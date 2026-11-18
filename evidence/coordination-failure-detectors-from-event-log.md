---
name: "Count coordination failures per arm from the event log"
kind: technique
attached_to:
  - {to: score-process-from-the-log, as: technique}
---
From an append-only log of task claims, locks, edits and dependencies, count coordination failures per coordination arm: a write overwritten by another actor, denied lock claims and the longest denial run per actor, and completions of already-completed tasks.

## Sources
- sources/repos/sarkar-dipankar__grite-corpus.md: grite-corpus mine/detectors and mine/run.py; committed data is a synthetic simulation and no results are reported

## History
- 2026-11-18 b154: created from the grite-corpus repo study
