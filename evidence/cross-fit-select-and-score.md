---
name: Cross-fit selection and scoring on disjoint runs
kind: technique
attached_to:
  - {to: many-comparisons-inflate-the-best, as: technique}
---
Split the runs of each candidate into a half that selects the winner and a half that scores it, and repeat over many random splits, so the score is not inflated by the selection.

## Sources
- notes/items/arxiv-org-abs-2610-38610.md: ten rollouts per branch split five to select and five to score, over 50 random splits

## History
- 2026-11-16 b11: created from Repairs for Whom
