---
name: Block repeated search calls past a count and redirect to batching
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Count the agent's search calls; from the 9th call on, block further searches and redirect it to a batch-execution tool.

## Sources
- notes/items/gh-mksglu-context-mode.md: README (unmeasured)

## History
- 2026-11-16 b53: created from context-mode
