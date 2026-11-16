---
name: Mutate only covered changed lines, one per line
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Make mutants only on changed lines that at least one test covers, at most one per line, and surface at most 7 per file.

## Sources
- notes/items/arxiv-org-abs-2102-11378.md: Sec. 2.1-2.3 and 4.1; operators tried in shuffled order until one applies

## History
- 2026-11-16 b25: created from Practical Mutation Testing at Scale
