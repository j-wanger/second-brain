---
name: Judge benchmark items by a fitted item response model
aliases: [item response theory, IRT item audit]
kind: technique
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: technique}
---
Fit a four-parameter item response model to the system-by-item pass matrix and judge each item by its difficulty, discriminability, guessing rate and feasibility ceiling, then keep the items that carry the most information.

## Sources
- notes/items/arxiv-org-abs-2505-15055.md: PSN-IRT over 12 models and 41,871 items; it predicted held-out cells at 0.80 accuracy and 0.85 AUC against about 0.72 for classical fits, rank stability tau 1.0 against 0.97
- notes/items/arxiv-org-abs-2505-15055.md: text embeddings and a GNN for items did worse than one-hot item ids, since similar item text does not mean similar measurement behaviour
- notes/items/arxiv-org-abs-2505-15055.md: with tens of examinees a four-parameter-per-item fit is badly underdetermined; simple per-item statistics are the usable form there (unmeasured)
- sources/repos/Joe-Hall-Lee__PSN-IRT.md: train.py fits P = c + (d - c) sigmoid(a(theta - b)) per item on a 0/1 model-by-item matrix

## History
- 2026-11-16 b26: created from PSN-IRT
- 2026-11-16 f-b26: Sources line on the four-parameter fit's limit with few examinees, moved from a bound on judge-eval-by-signal-to-noise (verifier b26, log 3246); statement unchanged
- 2026-11-17 b96: Sources line from the PSN-IRT repo
