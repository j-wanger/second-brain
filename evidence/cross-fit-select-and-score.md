---
name: Cross-fit selection and scoring on disjoint runs
kind: technique
attached_to:
  - {to: many-comparisons-inflate-the-best, as: technique}
---
Split the runs of each candidate into a half that selects the winner and a half that scores it, and repeat over many random splits, so the score is not inflated by the selection.

## Sources
- notes/items/arxiv-org-abs-2610-38610.md: ten rollouts per branch split five to select and five to score, over 50 random splits
- notes/items/arxiv-org-abs-2408-03314.md: the per-difficulty strategy pick needed cross-validation so it was not chosen on the split it was scored on
- notes/items/arxiv-org-abs-2508-13144.md: rank items by signal-to-noise on training data only; filtering the promotion or audit split by it overfits the selection (inferred)

## History
- 2026-11-16 b11: created from Repairs for Whom
- 2026-11-16 b16: Sources line from Snell et al. on test-time compute; statement unchanged
- 2026-11-16 b16: Sources line from Signal and Noise; statement unchanged
