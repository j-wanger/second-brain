---
name: One new correction carried across sessions in an emulated test; existing records went untested
kind: finding
attached_to:
  - {to: evaluate-memory-over-time, as: mixed}
---
In one emulated three-session test of two simplified memory designs, both carried one newly saved, scoped correction into a fresh session that applied it unprompted. The test added one fact; one design left 47 existing records undelivered.

## Sources
- sources/runs/exp-navigation.md: own run, preregistered, one run per arm; no model-based memory steps, hooks did not fire

## History
- 2026-11-25 b190: created from own run exp-navigation
