---
name: Credit each element by the mean score of every combination holding it
kind: technique
attached_to:
  - {to: search-memory-as-tested-factors, as: technique}
---
When combinations of elements, such as one prompt per node, are scored, credit each element with the mean score of every combination it appeared in: a crude marginal, a diagnostic beside a proper test, not the selection rule.

## Sources
- notes/items/gh-anative-lab-evoagentx.md: EvoPrompt optimizer _evaluate_combinations_and_update_node_scores; combinations capped at 200; diagnostic use is the note's

## History
- 2026-11-16 b67: created from EvoAgentX
