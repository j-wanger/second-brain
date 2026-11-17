---
name: A plan-execute-verify scaffold already cut closure without bug evidence
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
With a plan-execute-verify scaffold, repair agents closed without a bug-discriminating pass in 8.3% of rollouts, against 23.8% without it.

## Sources
- notes/items/arxiv-org-abs-2607-28871.md: scaffold comparison in the replay study

## History
- 2026-11-16 b62: created, from arXiv 2607.28871; a verify step placed before delivery
