---
name: Inject a file's past observations when the agent reads it
kind: technique
attached_to:
  - {to: memory-timing-schedule, as: technique}
---
Trigger memory on the action it concerns: a hook before each file read adds that file's prior observation timeline as context; files with no observations get nothing.

## Sources
- notes/items/gh-thedotmack-claude-mem.md: claude-mem's File Read Gate on PreToolUse Read
- sources/repos/thedotmack__claude-mem.md: file-context.ts; files under 1,500 bytes get nothing, up to 15 timeline items, code files from 32 KB denied, a 3 s worker budget that fails open (unmeasured)

## History
- 2026-11-16 b61: created from claude-mem
- 2026-11-18 b159: Sources line from the claude-mem repo study; statement unchanged
