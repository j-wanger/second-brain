---
name: Merge per code entity, not per line
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
Parse the base and both sides into code entities, match them once by name, type and scope, take an entity changed on one side as is, and run a three-way merge only on entities both sides changed.

## Sources
- notes/items/gh-ataraxy-labs-weave.md: weave's tree-sitter merge driver, crates/weave-core/src/v2/match_phase.rs; read, not run

## History
- 2026-11-17 b82: created from the weave repo study
