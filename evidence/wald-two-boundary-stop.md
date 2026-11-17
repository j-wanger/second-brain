---
name: Stop a sequential test at Wald's two boundaries, keep or futility
kind: technique
attached_to:
  - {to: many-comparisons-inflate-the-best, as: technique}
---
Set a launch threshold and both error rates first; keep when the log-likelihood ratio passes A = ln((1-β)/α), stop for futility below B = ln(β/(1-α)), else continue: +2.77 and −1.56 at α = 0.05, β = 0.20.

## Sources
- notes/items/arxiv-org-abs-2606-24871.md: SPRT-z; needs a burn-in of 100 units per arm, and each look adds a disjoint cohort, admitted only after its observation window closes

## History
- 2026-11-17 b72: created from SPRT-z
