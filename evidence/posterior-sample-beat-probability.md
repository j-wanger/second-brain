---
name: P(A beats B) from joint posterior samples
kind: technique
attached_to:
  - {to: small-n-needs-exact-intervals, as: technique}
---
For two models scored on independent items, draw 10_000 samples from each model's Beta posterior over accuracy and report the fraction in which A's accuracy exceeds B's as the probability that A beats B.

## Sources
- sources/repos/sambowyer__bayes_evals.md: independent_comparisons; a uniform prior by default; unmeasured

## History
- 2026-11-18 b153: created from the bayes_evals repo study
