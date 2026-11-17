---
name: A valid sequential test saves samples only when the effect is large
aliases: []
kind: tradeoff
parent: many-comparisons-inflate-the-best
hubs:
  - {hub: misleading-scores, role: primary}
relations: []
---
Applied to looking at a running comparison after every result: a valid sequential stop rule ends early when the true effect is large, but under no effect it runs longer than a fixed-N test.

## Implementations
- notes/items/evanmiller-org-sequential-ab-testing-html.md: the post's 2 sqrt(N) rule comes with tables of its sample size against a fixed-N test
- notes/items/arxiv-org-abs-2607-17409.md: a fixed-n test is valid only when the sample size is set in advance with no peeking; to stop early use an anytime-valid band, though at tens of items no sequential method stops meaningfully early (unmeasured)

## History
- 2026-11-17 f-b67: created (verifier b67, log 10519) as a child of many-comparisons-inflate-the-best: b67's store_gap said no idea covers the sample cost of sequential versus fixed-N testing, which makes the outcome new; sequential-test-sample-tradeoff moved here
- 2026-11-17 b76: refined with the anytime-valid LLM evaluation paper; statement unchanged
