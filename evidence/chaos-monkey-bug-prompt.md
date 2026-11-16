---
name: Prompt for a subtle bug with shuffled examples and no telltale comments
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Give the model one function and three shuffled examples of bug kinds, and ask for a subtle bug that keeps the signature and leaves no comment revealing it.

## Sources
- notes/items/arxiv-org-abs-2504-21798.md: SWE-smith LM Modify; highest yield after combining (56.0%) but its tasks trained a 7B student least well (5.7 against 8.6-9.2)

## History
- 2026-11-16 b25: created from SWE-smith
