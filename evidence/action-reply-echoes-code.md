---
name: Each action's reply shows the code it ran
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Echo, in each action's reply, the equivalent canonical code for the operation, so the agent sees exactly what it caused and the code can be reused as a test step.

## Sources
- notes/items/gh-microsoft-playwright-mcp.md: response.addAction; unmeasured

## History
- 2026-11-16 b60: created from the Playwright MCP repo study
