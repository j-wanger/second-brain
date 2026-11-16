---
name: Call a win only when it is significant and meaningful
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Decide A beats B on P(A > B), the share of paired runs A wins: require the bootstrap interval's lower bound above 0.5 (significant) and its upper bound above a chosen gamma such as 0.75 (meaningful).

## Sources
- notes/items/arxiv-org-abs-2103-03098.md: Bouthillier et al., Sec. 4.1; gamma=0.75 was tuned to published gains on five deep-learning tasks

## History
- 2026-11-16 b25: created from Accounting for Variance in ML Benchmarks
