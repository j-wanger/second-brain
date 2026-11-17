---
name: Combine fragments so order does not matter
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
Make the step that combines per-change fragments order-independent, such as pending changes for one package flattening to the highest bump, so fragment files never need merging.

## Sources
- notes/items/gh-changesets-changesets.md: docs/decisions.md

## History
- 2026-11-16 b45: created from changesets
