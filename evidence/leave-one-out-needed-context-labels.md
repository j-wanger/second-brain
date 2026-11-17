---
name: Label needed context by leave-one-out over fictional fact chains
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Generate multi-hop questions over fictional entities, so world knowledge cannot fill gaps, and label a paragraph as needed only if removing it alone, all others kept, leaves the question unanswerable by a solver.

## Sources
- sources/repos/TianyuCodings__S1-Arena.md: tasks/route/pruning.py and docs/tasks_route.md, gold for a context-pruning decision; unmeasured

## History
- 2026-11-17 b106: created from the S1-Arena repo study
