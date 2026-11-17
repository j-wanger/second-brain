---
name: Advice triggered by rules on the agent's actions raised resolve
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
Advice from a stronger model, given only when deterministic rules on the agent's next action fired, raised resolve over vanilla by +12.3, +15.2 and +5.5 points on one benchmark and +11.2, +10.6 and +5.0 on another.

## Sources
- notes/items/arxiv-org-abs-2608-06701.md: LivePlan Tables II-VIII; weak or mid executors with a stronger advisor; each setting ran once, one scaffold; the strongest executor gained least; total cost rose about $0.08 per instance on average

## History
- 2026-11-16 b51: created from LivePlan
