---
name: Keep an accuracy band valid at every look with per-value betting
aliases: [confidence sequence, anytime-valid interval]
kind: technique
attached_to:
  - {to: sequential-test-trades-samples, as: technique}
---
For each candidate accuracy on a grid, keep a running product of one-step e-values and drop the candidate once it reaches 1/alpha; the surviving set is a band valid at any stopping time.

## Sources
- notes/items/arxiv-org-abs-2607-17409.md: section 3, grids of 200 or 400 points; validity from Ville's inequality
- notes/items/icml-cc-virtual-2026-80000.md: CELEUS's EValueCS class over a grid of candidate means; per candidate, hedged 50/50 up and down log-wealth bets with capped sizes; Ville's inequality

## History
- 2026-11-17 b76: created from the anytime-valid LLM evaluation paper
- 2026-11-17 m-b75: Sources line from CELEUS, merged in from betting-confidence-sequence (b78, the same grid confidence sequence by betting, valid by Ville's inequality)
- 2026-11-17 f-m-b75: verifier m-b75 (log 12085): CELEUS Sources line regains the hedged up-and-down bets, capped sizes and grid over any mean that the merge dropped
