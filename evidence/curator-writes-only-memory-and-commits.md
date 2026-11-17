---
name: A memory curator can write only memory files and commits every run
kind: technique
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: technique}
---
Give the scheduled memory curator a tool set that can write only memory files and skills, and commit every run to a git store with a message built from the diff, so each memory change can be audited and reverted.

## Sources
- notes/items/gh-hkuds-nanobot.md: Dream cron job; the curator is a model; unmeasured

## History
- 2026-11-16 b60: created from the nanobot repo study
