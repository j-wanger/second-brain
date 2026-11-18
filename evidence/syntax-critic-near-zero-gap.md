---
name: "A syntax check barely separated correct from wrong patches"
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
  - {to: measure-checker-on-a-panel, as: evidence+}
---
On function-level coding tasks, a syntax critic had a pass-rate gap near zero between correct and incorrect candidates, while public tests had a large gap.

## Sources
- notes/items/arxiv-org-abs-2606-24453.md: Python function-level tasks only

## History
- 2026-11-16 b42: created from the Bayesian check-orchestration paper
