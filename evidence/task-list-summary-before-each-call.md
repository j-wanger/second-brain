---
name: Prepend the shared task list before every model call
kind: technique
attached_to:
  - {to: memory-timing-schedule, as: technique}
---
Before every model call in a loop the harness owns, prepend a terse summary of the shared task list (status counts, one line per task, the viewer's own marked) as a user message; on any store failure, skip it.

## Sources
- sources/repos/cooperbench__CooperBench.md: team_harness/loop_refresh.py; unmeasured

## History
- 2026-11-17 b120: created from the CooperBench repo study
