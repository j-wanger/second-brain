---
name: One writer path per source, read-only queries, a usage pass over query logs
kind: technique
attached_to:
  - {to: single-writer-agents, as: technique}
---
Give each source one writer path, run a resolver pass before consolidation, keep query sessions read-only, and run a usage pass over query transcripts, which roughly halved reading cost.

## Sources
- notes/items/anthropic-com-research-components-of-agent-memory.md: the post's wiki-distillation cookbook notebook

## History
- 2026-11-16 b61: created from Anthropic's Components of Agent Memory note
