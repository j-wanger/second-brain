---
name: Evaluator drives the running app and checks its state
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
The evaluator drives the running app through a browser automation tool, checks UI, API and database state, and files bugs.

## Sources
- notes/items/anthropic-com-engineering-harness-design-long-running-apps.md: Playwright MCP evaluator

## History
- 2026-11-16 b49: created from Anthropic's harness-design post
- 2026-11-16 f-b49: 'rather than reading the code' removed (verifier b49, log 7233): the evaluator also scores code quality
