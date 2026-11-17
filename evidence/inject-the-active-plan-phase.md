---
name: "Inject goal, next step and the active phase, not the plan's first lines"
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Inject a bounded view of the plan file; rather than its first N lines, send the goal, next step, current phase, the whole in-progress phase and the last three decisions, since head-N misses the active phase in long plans.

## Sources
- notes/items/gh-othmanadi-planning-with-files.md: planning-with-files inject-plan.sh, opt-in smart mode

## History
- 2026-11-16 b62: created, from the planning-with-files repo
