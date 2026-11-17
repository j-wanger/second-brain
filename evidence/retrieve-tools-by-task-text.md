---
name: Retrieve a few tool schemas by task text before the model call
aliases: [RAG-MCP]
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Keep every tool schema in an external index; before the model call, retrieve the few most similar to the task text and put only those in the prompt, so the model never sees the rest.

## Sources
- notes/items/arxiv-org-abs-2505-03275.md: RAG-MCP section 3.2 injects only the single best schema; the note infers top-k with small k is safer, since a top-1 retrieval miss leaves the model with nothing

## History
- 2026-11-17 b80: created from RAG-MCP
