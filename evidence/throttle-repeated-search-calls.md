---
name: Block repeated search calls past a count and redirect to batching
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Count the agent's search calls; from the 9th call on, block further searches and redirect it to a batch-execution tool.

## Sources
- notes/items/gh-mksglu-context-mode.md: README (unmeasured)
- sources/repos/mksglu__context-mode.md: src/search/flood-guard.ts; after 3 calls in 60 s one result per query, after 8 refused; counted per agent context so parallel subagents do not share one budget (unmeasured)

## History
- 2026-11-16 b53: created from context-mode
- 2026-11-18 b142: Sources line from the context-mode repo study; statement unchanged
