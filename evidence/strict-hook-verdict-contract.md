---
name: A guard answers with exactly one JSON object or an exit code that blocks
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Give a guard a strict verdict contract: exit 0 with exactly one JSON object on stdout applies its fields, exit 2 blocks with stderr as the reason; any stray stdout line breaks the parse.

## Sources
- notes/items/code-claude-com-docs-en-hooks.md: documented contract; other exits, timeouts and bad JSON are non-blocking errors

## History
- 2026-11-16 b43: created from the Claude Code hooks reference
