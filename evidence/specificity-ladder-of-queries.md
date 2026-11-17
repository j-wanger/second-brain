---
name: Read an agent's choices along one ladder of request specificity
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Have a model write queries for each tool server across one graded ladder of specificity, from a two-word request to a fully specified one, run each in a fresh session, and read the agent's selection per level.

## Sources
- notes/items/arxiv-org-abs-2602-18914.md: MCP description-smells paper, Section 5.1; 100 queries per server across 10 levels; tools given random UUID names so only the description matters

## History
- 2026-11-17 f-b73: created (verifier b73, log 11250): moved out of prompt-matrix-by-specificity-and-blast, whose statement is a multi-axis template matrix
- 2026-11-17 f-fix-b75: moved from planted-ground-truth to tool-interface-is-context (verifier fix-b75, log 12051): it measures how description wording steers tool choice, with no planted ground truth
