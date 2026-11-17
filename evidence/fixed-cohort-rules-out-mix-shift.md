---
name: Rerun a fixed cohort to rule out a mix shift
kind: technique
attached_to:
  - {to: compare-like-windows, as: technique}
---
When a metric degrades as scale grows, rerun one fixed cohort of the same queries at every scale; the same drop there rules out a change in query mix as the cause.

## Sources
- notes/items/arxiv-org-abs-2606-17519.md: Appendix D, a fixed cohort of 731 queries

## History
- 2026-11-17 b81: created from the enterprise tool-routing scaling paper
