---
name: Compare two systems on per-item paired differences
aliases: [paired differences, paired SE]
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Score both systems on the same items and take the interval of the per-item difference, not of each score apart. When both find the same items easy, the interval narrows for free. Report difference, its error, interval and correlation.

## Sources
- notes/items/arxiv-org-abs-2411-00640.md: Adding Error Bars to Evals, Section 4.2 and Equation 8; paired variance drops by 2 Cov(x_A, x_B)/n
- notes/items/gh-intel-dokimi.md: dokimi runs one question set with and without one context layer, grades both the same way and reports the paired delta per model, with Holm or BH correction across arms sharing one baseline

## History
- 2026-11-16 b4: created from Adding Error Bars to Evals
- 2026-11-16 b8: Sources line from dokimi; statement unchanged
