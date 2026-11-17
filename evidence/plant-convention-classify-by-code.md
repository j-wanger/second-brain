---
name: Plant a convention in nearby files and classify adoption by code
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
To measure whether an agent reuses an existing convention, plant it in neighbouring files at controlled counts, then classify the agent's code deterministically (regex or AST) as following it or not, with no model judge.

## Sources
- notes/items/arxiv-org-abs-2610-38244.md: the paper's design; the note's inferred use for reuse scoring

## History
- 2026-11-16 b52: created from the precedent-or-intent paper
