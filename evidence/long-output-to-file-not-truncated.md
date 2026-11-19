---
name: Write long tool output to a file instead of truncating it
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Send long shell and tool-server results to a file rather than truncating them; the agent runs tail on it, then reads more as needed.

## Sources
- notes/items/cursor-com-blog-dynamic-context-discovery.md: Cursor mechanism 1; claimed fewer needless summarizations, no number

## History
- 2026-11-16 b59: created from Cursor's dynamic context discovery post
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): per-call tool output written to a file
