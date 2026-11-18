---
name: Prune an inherited fork context to a byte budget
kind: technique
attached_to:
  - {to: share-full-traces-between-agents, as: technique}
---
Give a forked child the parent's context exact while it fits a 64 KiB budget; on overflow, a model summarizes spilled items, tool results first, treating transcript items as untrusted. Any failure stops the launch.

## Sources
- sources/repos/nicobailon__pi-subagents.md: src/shared/pruned-fork.ts, docs/configuration.md

## History
- 2026-11-18 b144: created from the pi-subagents repo
