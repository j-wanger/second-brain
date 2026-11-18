---
name: "A valid sequential test saves samples only when the effect is large"
kind: finding
attached_to:
  - {to: stop-repeats-on-the-decision, as: evidence-}
cap_exempt: "2026-11-18 set on main: demoted idea sequential-test-trades-samples, its lines kept verbatim"
---
A valid sequential stop rule ends early when the true effect is large and the sample is not tiny, but under no effect it runs longer than a fixed-N test.

## Sources

- notes/items/evanmiller-org-sequential-ab-testing-html.md: the post's 2 sqrt(N) rule comes with tables of its sample size against a fixed-N test
- sources/repos/gostevehoward__confseq.md: the library's betting-based confidence sequence bounds the mean of 0-1 observations such as pass/fail scores at every sample size, for sequential A/B comparison
- notes/items/gh-gostevehoward-confseq.md: confseq gives time-uniform confidence sequences and betting e-processes that stay valid at every sample size, for scoring a comparison item by item and stopping early
- notes/items/icml-cc-virtual-2026-80000.md: when grading is cheap and each agent run costly, run the stopping rule over agent replicates, not grading units, so a clear loser drops after a few runs (inferred)
- notes/items/arxiv-org-abs-2607-17409.md: a fixed-n test is valid only when the sample size is set in advance with no peeking; to stop early use an anytime-valid band, though at tens of items no sequential method stops meaningfully early (unmeasured)
- notes/items/icml-cc-virtual-2026-80000.md: anytime validity costs power at small n; an exact one-sided sign test at 5% rejects after 5 of 5 discordant wins, a betting test with lambda 0.5 needs about 8, so keep the fixed exact test unless the run really peeks (inferred arithmetic)
## History
- 2026-11-18 c: demoted from idea sequential-test-trades-samples: 'A valid sequential stop rule ends early when the true effect is large... under no effect it runs longer than a fixed-N test' is a statistical result that bounds the savings of 'stop adding eval repeats on the quantity the decision uses'; it decides no choice of its own.
