---
name: Paired, clustered and F1 intervals also under-cover at small N
kind: finding
attached_to:
  - {to: small-n-needs-exact-intervals, as: evidence+}
---
At small N, clustered standard errors, non-Bayes paired comparisons and bootstrap F1 intervals all under-covered; a Beta-Binomial per cluster, a paired Bayes model and a Dirichlet(1 + confusion counts) posterior fixed each.

## Sources
- notes/items/arxiv-org-abs-2503-01747.md: Bowyer et al., simulation; unpaired Bayes stayed valid but wider; limits clustered-standard-errors and paired-difference-comparison at small N

## History
- 2026-11-16 b16: created from Bowyer et al. on small-eval error bars
