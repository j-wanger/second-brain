---
name: "A posterior over checks ranked wrong outputs better than token probability"
kind: finding
attached_to:
  - {to: grader-surfaces-uncertainty, as: evidence+}
---
Used as an uncertainty score, a controller's posterior over check results ranked wrong outputs better (PRR .866) than token probability (.801) or raw tool success rate (.795).

## Sources
- notes/items/arxiv-org-abs-2606-24453.md: two benchmark subsets, one agent, one model

## History
- 2026-11-16 b42: created from the Bayesian check-orchestration paper
