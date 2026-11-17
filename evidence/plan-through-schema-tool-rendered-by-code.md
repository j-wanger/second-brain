---
name: Submit the plan through a schema-checked tool that renders it
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
The planner submits its test plan through a tool with a fixed schema (suites, tests, steps as an optional perform plus an expect list); the tool itself renders the plan as numbered markdown.

## Sources
- notes/items/playwright-dev-docs-test-agents.md: planner_save_plan takes a zod schema and writes markdown under specs/; unmeasured

## History
- 2026-11-16 b58: created from Playwright's test agents docs and code
