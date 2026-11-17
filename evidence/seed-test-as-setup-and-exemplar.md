---
name: A seed test sets up the run and shows the style
kind: technique
attached_to:
  - {to: build-on-what-the-workspace-holds, as: technique}
---
Give the test agent the user's small correct seed test; run it and pause, so the agent explores a live, set-up state, and use the same test as the model for setup and style.

## Sources
- notes/items/playwright-dev-docs-test-agents.md: planner_setup_page runs and pauses the seed test; generated files carry a seed header; unmeasured

## History
- 2026-11-16 b58: created from Playwright's test agents docs and code
