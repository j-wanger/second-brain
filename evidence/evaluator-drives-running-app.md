---
name: Evaluator drives the running app and checks its state
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
The evaluator drives the running app through a browser automation tool, checks UI, API and database state, and files bugs, rather than reading the code.

## Sources
- notes/items/anthropic-com-engineering-harness-design-long-running-apps.md: Playwright MCP evaluator

## History
- 2026-11-16 b49: created from Anthropic's harness-design post
