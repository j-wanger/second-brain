---
name: A triggered advisor gives exactly one next step and no commands
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
When a rule fires, give the advisor the issue, the trajectory since the last trigger, the rule's message as a hint and its previous guidance; it outputs exactly one next step, no commands or paths, at most every 5 steps.

## Sources
- sources/repos/Intelligent-CAT-Lab__Agent-Planner.md: plan_refiner/config/default.yaml: trajectory_scope recent, min_steps_between_refinements 5

## History
- 2026-11-17 b96: created from the LivePlan repo
