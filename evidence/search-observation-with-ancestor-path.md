---
name: Search a large observation instead of dumping it
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Offer a find tool over a large structured observation that returns matches with 3 lines of context under their ancestor path, with skipped siblings elided, so the agent need not read the whole thing.

## Sources
- notes/items/gh-microsoft-playwright-mcp.md: find.ts browser_find over the page snapshot; unmeasured

## History
- 2026-11-16 b60: created from the Playwright MCP repo study
