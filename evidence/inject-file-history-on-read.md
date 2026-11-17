---
name: Inject a file's past observations when the agent reads it
kind: technique
attached_to:
  - {to: memory-timing-schedule, as: technique}
---
Trigger memory on the action it concerns: a hook before each file read adds that file's prior observation timeline as context; files with no observations get nothing.

## Sources
- notes/items/gh-thedotmack-claude-mem.md: claude-mem's File Read Gate on PreToolUse Read

## History
- 2026-11-16 b61: created from claude-mem
