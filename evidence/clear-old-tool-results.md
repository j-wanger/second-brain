---
name: Clear old tool results before summarizing
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Clearing old tool results from the context is the lightest form of compaction.

## Sources
- notes/items/anthropic-com-engineering-effective-context-engineering-for-ai-agents.md: long-horizon section; guidance
- notes/items/arxiv-org-abs-2604-03515.md: OpenCode prunes old tool outputs beyond the latest 40k tokens before it summarizes

## History
- 2026-11-16 b58: created from Anthropic's context engineering post
- 2026-11-17 b80: Sources line from the scaffold taxonomy
