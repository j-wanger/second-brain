---
name: A valid sequential test saves samples only when the effect is large
aliases: []
kind: tradeoff
parent: many-comparisons-inflate-the-best
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: surrogate-scores-cut-eval-labels, type: overlaps, why: "shared: both stop labelling once an interval or test is settled; differs: that one cuts labels with a corrected surrogate, this one prices the stop rule itself"}
---
Applied to looking at a running comparison after every result: a valid sequential stop rule ends early when the true effect is large, but under no effect it runs longer than a fixed-N test.

## Implementations
- notes/items/evanmiller-org-sequential-ab-testing-html.md: the post's 2 sqrt(N) rule comes with tables of its sample size against a fixed-N test
- notes/items/icml-cc-virtual-2026-80000.md: anytime validity costs power at small n; an exact one-sided sign test at 5% rejects after 5 of 5 discordant wins, a betting test with lambda 0.5 needs about 8, so keep the fixed exact test unless the run really peeks (inferred arithmetic)

## History
- 2026-11-17 f-b67: created (verifier b67, log 10519) as a child of many-comparisons-inflate-the-best: b67's store_gap said no idea covers the sample cost of sequential versus fixed-N testing, which makes the outcome new; sequential-test-sample-tradeoff moved here
- 2026-11-17 b78: refined with CELEUS; betting-confidence-sequence (technique) attached; overlaps relation from the new idea surrogate-scores-cut-eval-labels; statement unchanged
