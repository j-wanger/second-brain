---
name: Judge a challenger policy only where it disagrees with the incumbent
kind: technique
attached_to:
  - {to: evaluate-some-of-what-the-filter-skips, as: technique}
  - {to: stage-harness-change-live, as: technique}
---
Run a challenger policy in shadow beside the incumbent; count only candidates where the two disagree, and execute the union of both sides' requested evaluations so neither side's outcomes are censored.

## Sources
- notes/items/arxiv-org-abs-2610-12086.md: EvoAlloc Sec. 4.2 and Appendix D.7; the window closes after 2 disagreements with a known full outcome

## History
- 2026-11-17 b77: created from EvoAlloc
- 2026-11-19 b168: attached to stage-harness-change-live as technique (promotion pass): a challenger runs in shadow beside the incumbent before replacing it
