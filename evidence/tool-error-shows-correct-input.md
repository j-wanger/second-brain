---
name: Tool errors show the correct input
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
When a tool call fails, return an actionable error that shows the correct input format, not a traceback or error code.

## Sources
- notes/items/anthropic-com-engineering-writing-tools-for-agents.md: the post's principles

## History
- 2026-11-16 b49: created from Anthropic's writing-tools post
