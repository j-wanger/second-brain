---
name: Analytic interval for an accuracy on N items
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
For accuracy p on N items, the 95% interval 1.96 * sqrt(p(1-p)/N) agrees with the bootstrap. At p=0.5 it is about ±23 points for N=18 and ±40 for N=6.

## Sources
- notes/items/arxiv-org-abs-2406-10229.md: section 3.1 for the form; the N=18 and N=6 figures are the note's arithmetic
- conflicts with: clt-interval-undercovers

## History
- 2026-11-16 b16: created from the benchmark-variance study
- 2026-11-16 b16: conflicts-with line to clt-interval-undercovers (Bowyer et al.: the CLT form under-covers at small N); statement unchanged
