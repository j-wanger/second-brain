---
name: A delete refuses on unpushed work; the confirming delete discards only what was shown
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
A delete refuses when the session has unpushed commits, and a second delete discards only what the refusal showed, so work that appears after the warning is not lost.

## Sources
- notes/items/code-claude-com-docs-en-agent-view.md: documented behaviour, not measured

## History
- 2026-11-16 b43: created from the Claude Code agent view docs
