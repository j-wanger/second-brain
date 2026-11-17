---
name: Split test writing into narrow roles joined by a readable plan
kind: technique
attached_to:
  - {to: fan-out-only-for-separable-work, as: technique}
---
Split end-to-end test writing into narrow roles (planner, generator, healer), each with its own tool allowlist, joined by a plain markdown plan that both a person and an agent can read.

## Sources
- notes/items/playwright-dev-docs-test-agents.md: Playwright's three test agents and its coverage prompt; unmeasured

## History
- 2026-11-16 b58: created from Playwright's test agents docs and code
