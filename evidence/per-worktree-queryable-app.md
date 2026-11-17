---
name: Boot the app per worktree with logs, metrics and traces the agent can query
kind: technique
attached_to:
  - {to: run-the-change-to-verify, as: technique}
---
Make the running app legible to the agent: each worktree boots its own instance, with browser DevTools, logs, metrics and traces the agent can query.

## Sources
- notes/items/openai-com-index-harness-engineering.md: legibility section

## History
- 2026-11-16 b61: created from OpenAI's harness engineering post
