---
name: Use agents' real wrong outputs as a second bug source
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Collect agent outputs that run but fail at least one hidden test, and keep them as a separate bug source beside planted ones, scored on its own.

## Sources
- notes/items/arxiv-org-abs-2607-03523.md: Anchored Self-Play BugSourceBench, wrong output from two models beside human-planted bugs, same tasks and tests

## History
- 2026-11-16 b26: created from Anchored Self-Play
