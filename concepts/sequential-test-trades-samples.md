---
name: A valid sequential test saves samples only when the effect is large
aliases: []
kind: tradeoff
parent: many-comparisons-inflate-the-best
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: stop-repeats-on-the-decision, type: overlaps, why: "shared: ending a run of eval trials early by a rule; differs: this idea gives the sample cost of a sequential comparison, that one says the stop target must match the decision"}
  - {to: surrogate-scores-cut-eval-labels, type: overlaps, why: "shared: both stop labelling once an interval or test is settled; differs: that one cuts labels with a corrected surrogate, this one prices the stop rule itself"}
status: dropped
demoted_to: sequential-test-trades-samples
---
Applied to looking at a running comparison after every result: a valid sequential stop rule ends early when the true effect is large and the sample is not tiny, but under no effect it runs longer than a fixed-N test.

## Implementations
- notes/items/evanmiller-org-sequential-ab-testing-html.md: the post's 2 sqrt(N) rule comes with tables of its sample size against a fixed-N test
- notes/items/arxiv-org-abs-2607-17409.md: a fixed-n test is valid only when the sample size is set in advance with no peeking; to stop early use an anytime-valid band, though at tens of items no sequential method stops meaningfully early (unmeasured)
- notes/items/gh-gostevehoward-confseq.md: confseq gives time-uniform confidence sequences and betting e-processes that stay valid at every sample size, for scoring a comparison item by item and stopping early
- notes/items/icml-cc-virtual-2026-80000.md: anytime validity costs power at small n; an exact one-sided sign test at 5% rejects after 5 of 5 discordant wins, a betting test with lambda 0.5 needs about 8, so keep the fixed exact test unless the run really peeks (inferred arithmetic)
- notes/items/icml-cc-virtual-2026-80000.md: when grading is cheap and each agent run costly, run the stopping rule over agent replicates, not grading units, so a clear loser drops after a few runs (inferred)
- sources/repos/gostevehoward__confseq.md: the library's betting-based confidence sequence bounds the mean of 0-1 observations such as pass/fail scores at every sample size, for sequential A/B comparison

## History
- 2026-11-17 f-b67: created (verifier b67, log 10519) as a child of many-comparisons-inflate-the-best: b67's store_gap said no idea covers the sample cost of sequential versus fixed-N testing, which makes the outcome new; sequential-test-sample-tradeoff moved here
- 2026-11-17 b78: refined with CELEUS; betting-confidence-sequence (technique) attached; overlaps relation from the new idea surrogate-scores-cut-eval-labels; statement unchanged
- 2026-11-17 b76: refined with the anytime-valid LLM evaluation paper; statement unchanged
- 2026-11-17 b77: overlaps relation to stop-repeats-on-the-decision added; statement unchanged
- 2026-11-17 b77: refined with confseq; betting-martingale-sign-test (technique) and anytime-validity-costs-power-at-tiny-n (evidence+) attached; statement unchanged
- 2026-11-17 m-b75: merge repair; lines the union merge left inside duplicated History sections moved back under their section, History joined; content unchanged
- 2026-11-17 f-b77: betting-test-needs-more-wins attached as evidence- (verifier b77, log 11861); statement hedged so it does not assert an early stop at tiny samples
- 2026-11-17 f-b78: CELEUS replicate-stopping line moved here from early-stop-pays-above-break-even (verifier b78, log 11927); statement unchanged
- 2026-11-17 b130: refined with the confseq repo study; statement unchanged
- 2026-11-18 b147: sign-flip-test-with-alpha-spending attached from the OpenQodex repo study; statement unchanged
- 2026-11-18 c: demoted to finding sequential-test-trades-samples on stop-repeats-on-the-decision: 'A valid sequential stop rule ends early when the true effect is large... under no effect it runs longer than a fixed-N test' is a statistical result that bounds the savings of 'stop adding eval repeats on the quantity the decision uses'; it decides no choice of its own.
