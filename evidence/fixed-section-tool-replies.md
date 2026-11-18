---
name: Build every tool reply in code with fixed sections in fixed order
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Build each tool response deterministically in code with fixed sections in a fixed order, such as error, result, code run, state and events.

## Sources
- notes/items/gh-microsoft-playwright-mcp.md: response.ts _build; unmeasured
- sources/repos/microsoft__playwright-cli-upstream-src.md: backend_response.ts; fixed sections, with tab headers added only when a snapshot is taken or a tab changed (unmeasured)

## History
- 2026-11-16 b60: created from the Playwright MCP repo study
- 2026-11-18 b142: Sources line from the Playwright backend excerpt; statement unchanged
