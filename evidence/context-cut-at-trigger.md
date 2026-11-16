---
name: Drop context edited after the trigger
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Build the agent's context as it stood at the trigger: drop comments and reviews created or edited after it, and read title and body from the event rather than refetching, closing the window for editing context after approval.

## Sources
- notes/items/gh-anthropics-claude-code-action.md: src/github/data/fetcher.ts

## History
- 2026-11-16 b20: created from the Claude Code GitHub Action
