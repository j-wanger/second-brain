---
name: One exclusive merge slot serializes conflict resolution
kind: technique
attached_to:
  - {to: single-writer-agents, as: technique}
---
Serialize conflict-prone work such as merge-conflict resolution through one exclusive slot record that one agent holds at a time, with a priority-ordered queue of waiters, so agents do not race to resolve conflicts and create new ones.

## Sources
- sources/repos/gastownhall__beads.md: cmd/bd/merge_slot.go; unmeasured

## History
- 2026-11-17 b127: created from the beads repo study
