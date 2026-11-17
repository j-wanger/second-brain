---
name: Hit-test a click target and fail with a named blocker
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Before a click, hit-test the target point; if an overlay would take the click or the target is hidden or disabled, fail with a named blocker instead of reporting success.

## Sources
- notes/items/gh-vercel-labs-agent-browser.md: check_node_interception

## History
- 2026-11-17 b81: created from vercel-labs/agent-browser
