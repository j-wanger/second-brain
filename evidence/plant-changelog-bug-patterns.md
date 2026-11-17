---
name: Plant bugs modelled on a project's recorded fixes
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Read a project's changelog for bugs recorded with their mechanism, such as index confusion between parallel arrays, wrap-around off-by-one or lifecycle callback order, and plant mutants of those shapes, so agents are tested on bugs people really made.

## Sources
- notes/items/gh-focus-trap-focus-trap.md: focus-trap CHANGELOG.md (8.2.4, 8.2.1); the value is the note's inference, not measured

## History
- 2026-11-17 b70: created from focus-trap
