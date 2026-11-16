---
name: The same model moves more across scaffolds than the leaderboard spread
aliases: [model-scaffold interaction]
kind: finding
attached_to:
  - {to: scaffolding-expires-with-the-model, as: evidence+}
---
One model under different scaffolds varied by up to 29.8 points, more than the 8.8-point top-30 spread; 6 of 9 difference-in-differences tests stayed significant after Holm, and scaffold orderings reversed across models.

## Sources
- notes/items/arxiv-org-abs-2609-17394.md: Sec. 4; observational design, as the authors flag; advice to evaluate the deployed model-scaffold pair
- conflicts with: harness-gains-transfer-across-models
- conflicts with: harness-swap-flips-like-rerun

## History
- 2026-11-16 b7: created from the SWE-bench convergence audit
- 2026-11-16 b18: conflicts line added for harness-swap-flips-like-rerun; statement unchanged
