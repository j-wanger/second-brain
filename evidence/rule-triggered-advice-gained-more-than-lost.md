---
name: Rule-triggered advice resolved far more runs than it broke
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
Against no intervention, rule-triggered advice turned 76 unresolved runs resolved and 21 resolved runs unresolved on 500 Verified tasks with one executor, and 35 against 3 on 264 Pro tasks; a periodic advisor on Pro lost 16 for 35 gained.

## Sources
- sources/repos/Intelligent-CAT-Lab__Agent-Planner.md: analysis/tables/ru_transition.md, DeepSeek-V3 executor; incomplete runs count as unresolved; runs per setting not stated; the authors list run randomness and lucky vanilla passes as causes of transitions

## History
- 2026-11-17 b96: created from the LivePlan repo
