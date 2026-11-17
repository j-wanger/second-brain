---
name: At startup, mark runs still recorded as running as ended
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
At startup, find every execution the database still records as running and mark it no longer running, so a crash does not leave run records claiming live work.

## Sources
- notes/items/gh-bloopai-vibe-kanban.md: Vibe Kanban cleanup_orphan_executions; the note would mark such rows failed
- notes/items/gh-nukesor-pueue.md: on restore pueue marks running tasks Killed and pauses any group with queued tasks, so a crash never starts old work unasked

## History
- 2026-11-16 b66: created from Vibe Kanban
- 2026-11-17 b85: Sources line from pueue
