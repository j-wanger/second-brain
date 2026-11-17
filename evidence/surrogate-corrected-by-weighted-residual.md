---
name: Combine observed losses, surrogate scores and a weighted residual
kind: technique
attached_to:
  - {to: surrogate-scores-cut-eval-labels, as: technique}
---
Each round, combine the observed losses, surrogate scores for unlabelled items, and an inverse-probability-weighted correction from the new item's residual. Sample items by label-free proxies of surrogate error, with a positive floor on every item's probability.

## Sources
- notes/items/icml-cc-virtual-2026-80000.md: Eq. 1 and Thm. 4; proxies are target/surrogate disagreement, dispersion or entropy; the code clips importance weights at 20, which may bias the point estimate slightly (the note's inference)

## History
- 2026-11-17 b78: created from CELEUS
