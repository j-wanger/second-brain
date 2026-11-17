---
name: Compact to a summary plus the most recently read files
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Near the context limit, summarize and restart with the summary plus the five most recently read files; tune the summary prompt for recall first, then precision.

## Sources
- notes/items/anthropic-com-engineering-effective-context-engineering-for-ai-agents.md: long-horizon section; guidance, no evaluation

## History
- 2026-11-16 b58: created from Anthropic's context engineering post
