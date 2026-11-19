---
name: Search a large observation instead of dumping it
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Offer a find tool over a large structured observation that returns matches with 3 lines of context under their ancestor path, with skipped siblings elided, so the agent need not read the whole thing.

## Sources
- notes/items/gh-microsoft-playwright-mcp.md: find.ts browser_find over the page snapshot; unmeasured
- notes/items/gh-microsoft-playwright-cli.md: the CLI's find command greps the snapshot with three lines of context, so the agent need not load the whole tree

## History
- 2026-11-16 b60: created from the Playwright MCP repo study
- 2026-11-17 b81: Sources line from microsoft/playwright-cli; statement unchanged
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): find tool over a large observation
