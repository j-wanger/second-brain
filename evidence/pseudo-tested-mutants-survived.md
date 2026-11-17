---
name: Mutants in pseudo-tested methods survived far more often
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Ordinary mutants planted in pseudo-tested methods were killed far less often than in methods whose effects a test detected: average gap 52 points, Wilcoxon p < 0.01, effect size 1.5. Coverage correlated with the pseudo-tested ratio at -0.67.

## Sources
- notes/items/arxiv-org-abs-1807-05030.md: Section 4 with PITest; the authors argue the ratio tracks oracle quality more than coverage

## History
- 2026-11-16 b54: created from the pseudo-tested methods study
