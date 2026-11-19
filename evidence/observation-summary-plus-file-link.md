---
name: After an action, reply with a summary and a link; give the full view on request
kind: technique
attached_to:
  - {to: memory-timing-schedule, as: technique}
  - {to: tool-interface-is-context, as: technique}
---
After an action, reply with a short status and counts (such as console errors and warnings) and write the full observation and new log entries to files linked from the reply; an explicit request returns the full view inline.

## Sources
- notes/items/gh-microsoft-playwright-mcp.md: response.ts, inferred from code, not run; output files are deleted oldest-first past a byte budget; value unmeasured
- notes/items/gh-microsoft-playwright-cli.md: the CLI over the same backend writes each accessibility snapshot to a file and replies with only a link; the agent reads it only if needed
- sources/repos/microsoft__playwright-cli-upstream-src.md: backend_response.ts; the snapshot YAML goes to a page-*.yml file with only a link in the reply unless requested inline (unmeasured)

## History
- 2026-11-16 b60: created from the Playwright MCP repo study
- 2026-11-17 b81: Sources line from microsoft/playwright-cli; statement unchanged
- 2026-11-18 b142: Sources line from the Playwright backend excerpt; statement unchanged
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): per-call tool reply shaped as summary plus file link
