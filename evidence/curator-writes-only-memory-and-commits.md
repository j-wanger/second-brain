---
name: A memory curator can write only memory files and commits every run
kind: technique
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: technique}
---
Give the scheduled memory curator a tool set that can write only memory files and skills, and commit every run to a git store with a message built from the diff, so each memory change can be audited and reverted.

## Sources
- notes/items/gh-hkuds-nanobot.md: Dream cron job; the curator is a model; unmeasured
- sources/repos/HKUDS__nanobot.md: docs/memory.md GitStore records each Dream change; only Dream tasks may edit profile and long-term memory, and session history sits outside the agent's workspace

## History
- 2026-11-16 b60: created from the nanobot repo study
- 2026-11-17 b94: Sources line from the nanobot repo note
