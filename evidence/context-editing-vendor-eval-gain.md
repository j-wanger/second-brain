---
name: Context editing raised internal agentic-search scores and cut tokens
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
On unnamed internal evals, a memory tool plus context editing scored 39% over baseline on agentic search and context editing alone 29%; on a 100-turn web search, context editing cut token use by 84%.

## Sources
- notes/items/anthropic-com-engineering-effective-context-engineering-for-ai-agents.md: from the linked product post; unnamed internal evals, partly a launch note, not reproducible

## History
- 2026-11-16 b58: created from Anthropic's context engineering post
