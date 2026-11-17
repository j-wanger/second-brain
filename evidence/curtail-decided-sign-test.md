---
name: Curtail an exact sign test once its verdict is decided
kind: technique
attached_to:
  - {to: stop-repeats-on-the-decision, as: technique}
---
With the number of discordant cells planned, stop scoring a variant once its wins or losses fix the final one-sided p-value whatever the remaining cells show; selection is unchanged by construction.

## Sources
- notes/items/arxiv-org-abs-2608-14425.md: the note author's design, not from the paper; needs no prior and requires scoring cells in random order
- notes/items/icml-cc-virtual-2026-74528.md: the note author infers curtailment is exact and costs nothing in error rate, with a Wald SPRT on discordant counts as a second option

## History
- 2026-11-17 b77: created from the Bayesian optimal-stopping paper
- 2026-11-17 b77: Sources line from the ICML workshop poster note on the same paper
