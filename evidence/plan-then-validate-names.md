---
name: "Plan tests as actions, check named files exist in code"
kind: technique
attached_to:
  - {to: self-correction-needs-external-signal, as: technique}
---
Have the model plan tests as read, write and modify actions with no code, check with a deterministic validator that every named file and function exists, and feed that result to a revise-the-plan call before writing.

## Sources
- notes/items/arxiv-org-abs-2502-05368.md: Sec 4.1 action planner; loop up to 5 times, most stop within 2

## History
- 2026-11-16 b55: created, from the Otter paper note
