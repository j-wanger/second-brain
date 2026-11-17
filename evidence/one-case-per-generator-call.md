---
name: Call the generator once per plan case with a small brief
kind: technique
attached_to:
  - {to: one-unit-per-fresh-session, as: technique}
---
An orchestrator calls the test generator once per plan case, one after another, not in parallel, with a small brief (suite, test name, target file, seed file, body), so each call sees one case only.

## Sources
- notes/items/playwright-dev-docs-test-agents.md: the coverage prompt's generator loop; whether this catches more bugs than one long session is not measured

## History
- 2026-11-16 b58: created from Playwright's test agents docs and code
