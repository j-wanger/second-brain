---
name: Compare memory systems at equal retrieval scope
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Define retrieval scope as tokens shown to the model over tokens in the store, and raise each compared system's top-k until its scope at least matches the baseline's, so none wins by seeing more.

## Sources
- notes/items/arxiv-org-abs-2610-34073.md: the paper's fairness control

## History
- 2026-11-16 b40: created from Memory Tax
