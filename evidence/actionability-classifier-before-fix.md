---
name: Generate fixes only for comments a classifier marks actionable
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Pass every review comment through an actionability classifier, checked against hand-labelled comments, and generate a patch only for those it marks actionable.

## Sources
- notes/items/arxiv-org-abs-2507-13499.md: MetaMateCR few-shot GPT-4o classifier, F1 0.85 on 240 hand-labelled comments

## History
- 2026-11-16 b50: created from MetaMateCR
