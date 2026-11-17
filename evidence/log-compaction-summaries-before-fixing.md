---
name: Log compaction summaries before building any re-injection
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
Before building re-injection after compaction, append each compaction summary and its time to a file outside version control, and check later drift cases against it to see what was actually lost.

## Sources
- notes/items/code-claude-com-docs-en-hooks.md: the note's proposal; not run

## History
- 2026-11-16 b43: created from the Claude Code hooks reference
