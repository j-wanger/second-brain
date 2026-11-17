---
name: Tool definitions cost tens of thousands of tokens before the request
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Agents wired to several MCP servers spend 55K to 134K tokens on tool definitions before reading the request, and pick wrongly among similar names.

## Sources
- notes/items/anthropic-com-engineering-advanced-tool-use.md: the post's motivation

## History
- 2026-11-16 b61: created from Anthropic's advanced tool use post
