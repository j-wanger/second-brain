---
name: Let a note be locked one way against tool writes
kind: technique
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: technique}
---
A note marked locked refuses every tool write, edit, overwrite and delete, and no write can remove or weaken the lock. Direct file access bypasses it.

## Sources
- sources/repos/basicmachines-co__basic-memory.md: docs/LOCKED_NOTES.md: writes to a locked note return 423 (unmeasured)

## History
- 2026-11-17 b116: created from the Basic Memory repo note
