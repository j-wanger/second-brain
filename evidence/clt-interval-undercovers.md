---
name: The usual error bar under-covers on small evals
kind: finding
attached_to:
  - {to: small-n-needs-exact-intervals, as: evidence+}
---
At N=100, a nominal 95% CLT interval covered only 92.5% and the bootstrap also under-covered; Wilson and the Beta(1+S, 1+N-S) posterior hit nominal coverage. The CLT interval collapses to zero width at 0/N or N/N.

## Sources
- notes/items/arxiv-org-abs-2503-01747.md: Bowyer et al., simulated data from a known generative model; Clopper-Pearson was valid but too wide; models item sampling, not repeated runs of one agent on one item
- conflicts with: analytic-accuracy-interval

## History
- 2026-11-16 b16: created from Bowyer et al. on small-eval error bars
