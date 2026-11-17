---
name: Enforce a parallel cap in the launcher from live processes
kind: technique
attached_to:
  - {to: cap-parallel-agents-at-the-constraint, as: technique}
---
Enforce the cap where work launches: start queued work only when its group has fewer live child processes than the limit. Count from the live process table, not status records, so a stale record cannot hold a slot.

## Sources
- notes/items/gh-nukesor-pueue.md: pueue's get_next_task_id; lowering the limit stops no running task

## History
- 2026-11-17 b85: created from pueue
