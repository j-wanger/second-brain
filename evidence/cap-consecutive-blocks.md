---
name: Let an action through after a few consecutive blocks
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
A blocking nudge drops the action and appends advice, but after 5 consecutive blocks it lets the action through, so a quality nudge cannot deadlock a run.

## Sources
- notes/items/arxiv-org-abs-2608-06701.md: LivePlan Algorithm 1

## History
- 2026-11-16 b51: created from LivePlan
