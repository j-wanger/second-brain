---
name: Each action's reply shows the code it ran
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Echo, in each action's reply, the equivalent canonical code for the operation, so the agent sees exactly what it caused and the code can be reused as a test step.

## Sources
- notes/items/gh-microsoft-playwright-mcp.md: response.addAction; unmeasured
- sources/repos/microsoft__playwright-cli-upstream-src.md: backend_verify.ts; each passing verification tool also records an assertion in the generated code, so checks become replayable test steps (unmeasured)

## History
- 2026-11-16 b60: created from the Playwright MCP repo study
- 2026-11-18 b142: Sources line from the Playwright backend excerpt; statement unchanged
