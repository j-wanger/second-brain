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
- sources/repos/kucherenko__jscpd.md: arguments a tool cannot use return a tool error saying what to fix, which the model reads and corrects; only unknown tools or malformed requests are protocol errors (unmeasured)
- sources/repos/pydantic__pydantic-ai.md: a wrong spill handle returns a message guiding the model to a valid handle, not an exception that consumes a retry, and withholds backend paths; unmeasured

## History
- 2026-11-16 b49: created from Anthropic's writing-tools post
- 2026-11-16 f-b60: Playwright MCP Sources line moved here from lint-message-names-the-fix (verifier b60, log 9284)
- 2026-11-18 b136: Sources line added from the jscpd repo study
- 2026-11-18 b150: Sources line from the Pydantic AI repo study; statement unchanged
