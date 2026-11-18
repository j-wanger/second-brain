---
name: Show each success rate with a Beta or Wilson interval
kind: technique
attached_to:
  - {to: small-n-needs-exact-intervals, as: technique}
---
Show each success rate as a Beta(1+successes, 1+failures) 95% interval, or a Wilson interval, next to the point estimate.

## Sources
- notes/items/arxiv-org-abs-2503-01747.md: the note's proposal from the paper; for 4/6 the interval is roughly 0.3 to 0.9
- notes/items/gh-sambowyer-bayes-evals.md: independent_intervals; the note's proposal: 5 of 6 caught gives roughly 0.42 to 0.96

## History
- 2026-11-16 b16: created from Bowyer et al. on small-eval error bars
- 2026-11-16 b69: attached a second source (bayes_evals repo)
- 2026-11-18 b153: Sources line from the bayes_evals repo study; statement unchanged
- 2026-11-18 f-b153: verifier b153 (log 20432): a second study of one repository is not a second source (verifier precedent, f-b144); independent_intervals is already cited; sambowyer__bayes_evals line removed; statement unchanged
