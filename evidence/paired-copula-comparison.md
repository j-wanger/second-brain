---
name: "Paired Bayesian comparison over the 2x2 outcome table"
kind: technique
attached_to:
  - {to: small-n-needs-exact-intervals, as: technique}
---
For two models on the same binary items, fit a Gaussian copula to the both, A-only, B-only and neither counts, by importance sampling from the prior, and report the probability that A is more accurate.

## Sources
- notes/items/gh-sambowyer-bayes-evals.md: paired_comparisons; read from code: no seed, no tests, no effective-sample-size check, weights collapse at large n or sharp gaps, and concordant cells sway the ranking
- sources/repos/sambowyer__bayes_evals.md: paired_comparisons from the 2x2 table; the correlation prior is 2*Beta(4,2)-1

## History
- 2026-11-16 b69: created from the bayes_evals repo
- 2026-11-18 b153: Sources line from the bayes_evals repo study; statement unchanged
