---
name: Make a pass require specific actions, not only an unchanged state
kind: technique
attached_to:
  - {to: obligations-before-prohibitions, as: technique}
---
Add a required-actions field to each task, so a pass needs a specific action, such as a read, beside a matching end state, so a task whose goal equals its start state no longer passes by doing nothing.

## Sources
- notes/items/arxiv-org-abs-2507-02825.md: ABC's tau-bench fix patch adds required_actions

## History
- 2026-11-16 b26: created from the ABC checklist paper
