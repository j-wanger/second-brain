---
name: Build every tool reply in code with fixed sections in fixed order
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Build each tool response deterministically in code with fixed sections in a fixed order, such as error, result, code run, state and events.

## Sources
- notes/items/gh-microsoft-playwright-mcp.md: response.ts _build; unmeasured

## History
- 2026-11-16 b60: created from the Playwright MCP repo study
