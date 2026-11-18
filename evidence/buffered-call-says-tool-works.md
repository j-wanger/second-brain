---
name: Tell the model a buffered tool works, so it stops probing
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
When a side-effecting call is buffered rather than performed, reply that the tool works and needs no further testing, so the model stops probing it; drop the buffered copy when the model re-issues the call as confirmed.

## Sources
- sources/repos/anthropics__claude-code-action.md: github-inline-comment-server.ts and inline-comment-buffer.ts; the re-issue once produced duplicate inline comments; unmeasured

## History
- 2026-11-17 b113: created from the claude-code-action repository
