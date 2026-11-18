---
name: Parallel agents claim tasks by committing a lock file
kind: technique
attached_to:
  - {to: single-writer-agents, as: technique}
---
With no orchestrator, an agent claims a task by committing a lock file to a shared repo; when two race, the losing push makes that agent pick another task. It deletes the lock when done.

## Sources
- notes/items/anthropic-com-engineering-building-c-compiler.md: current_tasks/ in the C compiler run, 16 agents on a bare upstream repo; the note counts 477 lock claims and 89 unlocks in the last 1,000 commits, and thirteen locks with no owner or lease left at the final commit, all dated the last day (in flight or abandoned, cause unknown)
- sources/repos/anthropics__claudes-c-compiler.md: current_tasks/ holds one file per claimed task with its plan and a Started date; ideas/ and projects/ hold backlogs

## History
- 2026-11-16 b32: created from the C compiler post
- 2026-11-16 f-b32: Sources note gains the lock counts and the locks left at the end, cause unknown (verifier b32, log 4247), replacing the dropped finding commit-locks-went-stale
- 2026-11-17 b113: Sources line from the claudes-c-compiler repository; statement unchanged
