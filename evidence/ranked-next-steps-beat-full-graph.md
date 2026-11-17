---
name: A short ranked list of likely next steps beat the full workflow graph as context
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Given next-action probabilities plus the top 15 continuations from the current state, an LLM predicted the logged next action 65.1% top-1, against 52.2% with the full graph and 52.9% with Agent Workflow Memory.

## Sources
- notes/items/arxiv-org-abs-2608-23670.md: paper Sec. 4.2, Table 3; one tau2 suite; measures next-action prediction, not task success

## History
- 2026-11-17 b75: created from the agent-trace automata paper
