---
name: Readable IDs in tool output cut hallucinations
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
Returning names or small 0-indexed IDs instead of UUIDs in tool output reduced hallucinations in retrieval tasks.

## Sources
- notes/items/anthropic-com-engineering-writing-tools-for-agents.md: no numbers given

## History
- 2026-11-16 b49: created from Anthropic's writing-tools post
