---
name: An anytime-valid betting test needs more straight wins than a sign test
kind: finding
attached_to:
  - {to: sequential-test-trades-samples, as: evidence+}
---
At alpha 0.05, a betting test with lambda 0.5 needs 8 straight discordant wins (1.5^8 = 25.6 past 20), against 5 of 5 for an exact one-sided sign test; lambda 1 needs 5 but dies on one loss.

## Sources
- notes/items/arxiv-org-abs-2210-01948.md: the note author's arithmetic, not from the paper; anytime validity may cost more power than early stopping saves when discordant items are few
- notes/items/gh-gostevehoward-confseq.md: the note author's arithmetic from confseq's code defaults, not a run

## History
- 2026-11-17 b76: created from the game-theoretic statistics survey
- 2026-11-17 m-b75: Sources line from the confseq note, merged in from anytime-validity-costs-power-at-tiny-n (b77, the same 5-of-5 versus about 8 wins arithmetic)
