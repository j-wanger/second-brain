---
name: Blend observed accuracy on seen items with predicted accuracy on unseen ones
kind: technique
attached_to:
  - {to: subset-stratified-by-past-outcome, as: technique}
---
Fit a new model's ability on its 100 seen items; estimate the full score as observed accuracy there plus item-response predictions for unseen items, weighted by the seen share, then mix with the anchor-weighted estimate by a tuned weight.

## Sources
- sources/repos/felipemaiapolo__tinyBenchmarks.md: tinyBenchmarks/__init__.py, p-IRT and gp-IRT; optimal_lambdas per scenario

## History
- 2026-11-17 b125: created from the tinyBenchmarks repo study
