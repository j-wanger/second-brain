---
name: Parallel agents claim tasks by committing a lock file
kind: technique
attached_to:
  - {to: single-writer-agents, as: technique}
---
With no orchestrator, an agent claims a task by committing a lock file to a shared repo; when two race, the losing push makes that agent pick another task. It deletes the lock when done.

## Sources
- notes/items/anthropic-com-engineering-building-c-compiler.md: current_tasks/ in the C compiler run, 16 agents on a bare upstream repo

## History
- 2026-11-16 b32: created from the C compiler post
