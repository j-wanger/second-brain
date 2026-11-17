---
name: Cap injected context and send the rest to a file with a preview
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Cap context a hook injects at 10,000 chars; longer text goes to a file and the agent sees a 2,000-char preview.

## Sources
- notes/items/code-claude-com-docs-en-hooks.md: documented limits for additionalContext and plain stdout
- sources/repos/aerovato__operator-memory.md: the repo's Claude Code injection guide confirms the cap from the live docs; a 36,009-character prompt section added another way arrived intact

## History
- 2026-11-16 b43: created from the Claude Code hooks reference
- 2026-11-17 b110: Sources line from the operator-memory repo study
