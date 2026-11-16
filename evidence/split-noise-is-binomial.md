---
name: Data-split noise followed a binomial on test-set size
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
The variance from the data split was well explained by a plain binomial on the test-set size, so small test sets set the limit on how precisely a score is known.

## Sources
- notes/items/arxiv-org-abs-2103-03098.md: Bouthillier et al., Figure 2

## History
- 2026-11-16 b25: created from Accounting for Variance in ML Benchmarks
