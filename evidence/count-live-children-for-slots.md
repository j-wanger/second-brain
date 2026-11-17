---
name: Enforce a parallel cap in the launcher, counting live work in the constraint's unit
kind: technique
attached_to:
  - {to: cap-parallel-agents-at-the-constraint, as: technique}
---
Enforce the cap where work launches, counting live work, not status records, in the unit the constraint sees, such as an open worktree whose branch is unmerged (inferred). Counting live child processes suits only one-process jobs.

## Sources
- notes/items/gh-nukesor-pueue.md: pueue's get_next_task_id counts live child processes, so a stale record cannot hold a slot, but a job spanning several processes frees its slot between them; lowering the limit stops no running task

## History
- 2026-11-17 b85: created from pueue
- 2026-11-17 f-b85: statement reworded to the note's general lesson (verifier b85, log 12866): count live work in the unit the constraint sees; pueue's per-process count is one instance that suits one-process jobs only, as the bound on cap-parallel-agents-at-the-constraint says
