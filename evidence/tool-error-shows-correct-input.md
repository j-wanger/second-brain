---
name: Tool errors show the correct input
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
When a tool call fails, return an actionable error that shows the correct input format, not a traceback or error code.

## Sources
- notes/items/anthropic-com-engineering-writing-tools-for-agents.md: the post's principles
- notes/items/gh-microsoft-playwright-mcp.md: a stale element handle fails with a fixed message to capture a new snapshot, and a malformed target gets an error saying how to fix it (unmeasured)

## History
- 2026-11-16 b49: created from Anthropic's writing-tools post
- 2026-11-16 f-b60: Playwright MCP Sources line moved here from lint-message-names-the-fix (verifier b60, log 9284)
