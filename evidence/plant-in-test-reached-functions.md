---
name: Plant bugs only in functions an existing test reaches
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Instrument every function entry, run each existing test, and record which functions it reaches; inject bugs only into reached functions, so every planted bug is reachable.

## Sources
- notes/items/arxiv-org-abs-2609-36635.md: Section 3.1 execution context; differs from plant-only-where-reached, which replays a reference with canaries

## History
- 2026-11-16 b27: created from WitnessGym
