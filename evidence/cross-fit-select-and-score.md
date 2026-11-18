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
- sources/repos/lyj20071013__repairs-for-whom.md: framework/repair_eval/evaluate.py; the selector sees only the selection fold, capped at its budget, and is scored on the other fold

## History
- 2026-11-16 b11: created from Repairs for Whom
- 2026-11-16 b16: Sources line from Snell et al. on test-time compute; statement unchanged
- 2026-11-16 b16: Sources line from Signal and Noise; statement unchanged
- 2026-11-16 f-b16: Signal and Noise Sources line removed (verifier b16: it used project split names, and holding items out of selection is not cross-fit's split of each candidate's runs into select and score halves); statement unchanged
