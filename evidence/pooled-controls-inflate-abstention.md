---
name: Easy controls pooled with real cases made abstention look like a gain
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
---
Pooling 32 wrong-repo controls made lexical abstention look like a gain (0.461 to 0.496); it abstained on all 32 controls but 34% of natural no-answer cases, and on natural cases alone fell 0.499 to 0.294.

## Sources
- notes/items/arxiv-org-abs-2607-24882.md: section 8.8; threshold tuned on repo-grouped folds, tested on held-out repos; every ranker got worse on natural cases alone
- conflicts with: top-score-abstention-unreliable

## History
- 2026-11-16 b30: created from Agent Retrieval Bench
- 2026-11-17 b124: conflicts line added; the repo's paper text reports the 0.461 to 0.496 lift on the natural split, not the pooled one
