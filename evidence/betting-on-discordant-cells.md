---
name: Bet on each discordant item to compare two variants sequentially
kind: technique
attached_to:
  - {to: sequential-test-trades-samples, as: technique}
---
For each discordant item, multiply wealth by (1 + lambda) on a variant win and (1 - lambda) on a loss, lambda fixed in advance. Promote when wealth reaches 1/alpha; drop when the mirror bet on the champion does.

## Sources
- notes/items/arxiv-org-abs-2210-01948.md: the note author's adaptation of testing by betting to paired pass/fail cells; not from the paper, unmeasured
- notes/items/arxiv-org-abs-2607-17409.md: the note's paired form: each discordant cell is +1 or -1, wealth is the product of 1 + lambda*x, stop at 1/alpha; not derived by the paper

## History
- 2026-11-17 b76: created from the game-theoretic statistics survey
- 2026-11-17 b76: Sources line from the anytime-valid LLM evaluation paper; statement unchanged
