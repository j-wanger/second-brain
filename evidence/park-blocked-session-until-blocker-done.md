---
name: Park a blocked task's session until its blocker is done
kind: technique
attached_to:
  - {to: one-unit-per-fresh-session, as: technique}
---
A session for a task with unresolved blockers is parked without a worktree or runner; the tracker is told it will start later, and the last blocker's completion replays its start. A stacked task branches from its blocker's branch.

## Sources
- sources/repos/cyrusagents__cyrus.md: EdgeWorker.ts parked sessions and graphite-orchestrator.md (unmeasured)

## History
- 2026-11-17 b121: created from the Cyrus repo study
