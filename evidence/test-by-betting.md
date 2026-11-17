---
name: Test by betting, and stop whenever wealth reaches 1/alpha
aliases: [e-values, anytime-valid test, Ville's inequality]
kind: technique
attached_to:
  - {to: many-comparisons-inflate-the-best, as: technique}
  - {to: sequential-test-trades-samples, as: technique}
---
Start wealth at 1 and multiply it per observation by a payoff whose expected value under the null is at most 1; reject the first time wealth reaches 1/alpha. The test stays valid when checked after every observation.

## Sources
- notes/items/arxiv-org-abs-2210-01948.md: Ramdas et al. survey, Sections 1.2 and 2.5-2.6; e-values also combine, averages under any dependence and products when each is valid given the past (Sections 2.9-2.10)

## History
- 2026-11-17 b76: created from the game-theoretic statistics survey
