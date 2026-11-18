---
name: Tool search cut definition overhead and raised a vendor eval's accuracy
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Tool search cut definition overhead from about 77K to 8.7K tokens, and MCP-eval accuracy rose from 49% to 74% on Opus 4 and from 79.5% to 88.1% on Opus 4.5; no task count, variance or released eval.

## Sources
- notes/items/anthropic-com-engineering-advanced-tool-use.md: vendor numbers; shorter context and fewer choices change together

## History
- 2026-11-16 b61: created from Anthropic's advanced tool use post
