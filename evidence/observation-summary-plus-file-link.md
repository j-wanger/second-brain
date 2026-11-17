---
name: After an action, reply with a summary and a link; give the full view on request
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
  - {to: memory-timing-schedule, as: technique}
---
After an action, reply with a short status and counts (such as console errors and warnings) and write the full observation and new log entries to files linked from the reply; an explicit request returns the full view inline.

## Sources
- notes/items/gh-microsoft-playwright-mcp.md: response.ts, inferred from code, not run; output files are deleted oldest-first past a byte budget; value unmeasured
- notes/items/gh-microsoft-playwright-cli.md: the CLI over the same backend writes each accessibility snapshot to a file and replies with only a link; the agent reads it only if needed

## History
- 2026-11-16 b60: created from the Playwright MCP repo study
- 2026-11-17 b81: Sources line from microsoft/playwright-cli; statement unchanged
