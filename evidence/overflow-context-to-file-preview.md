---
name: Cap injected context and send the rest to a file with a preview
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Cap context a hook injects at 10,000 chars; longer text goes to a file and the agent sees a 2,000-char preview.

## Sources
- notes/items/code-claude-com-docs-en-hooks.md: documented limits for additionalContext and plain stdout

## History
- 2026-11-16 b43: created from the Claude Code hooks reference
