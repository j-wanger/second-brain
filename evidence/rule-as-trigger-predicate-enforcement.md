---
name: Write each runtime rule as trigger, predicate and enforcement
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Express each runtime rule as a triple: a trigger (a tool name, before an action, a state change, or finish), predicates that return true on a violation, and an enforcement (stop, skip, user inspection, or re-plan).

## Sources
- notes/items/arxiv-org-abs-2503-18666.md: Sec. 3; src/rule.py and src/enforcement.py; invoke_action is in the grammar but unimplemented

## History
- 2026-11-16 b41: created from the AgentSpec paper
