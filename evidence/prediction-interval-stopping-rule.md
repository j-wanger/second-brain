---
name: Add repeats until the prediction interval is narrow enough
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Report a 95% prediction interval for a future mean of n repeats, mean +/- t(0.975, n-1) * s * sqrt(2/n), and add repeats one at a time until its width falls below a chosen threshold.

## Sources
- notes/items/arxiv-org-abs-2410-03492.md: Eq. 1-3 and Section 6; repeats treated as independent; the suggested 0.01 threshold means nothing on very small item sets

## History
- 2026-11-16 b16: created from the benchmark-nondeterminism study
