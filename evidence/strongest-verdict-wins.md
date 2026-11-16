---
name: Overlapping guards resolve to the strongest verdict
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Evaluate every guard, then pick one verdict by strict priority (halt, deny, block, ask, modify, allow) and join all their reasons.

## Sources
- notes/items/gh-eqtylab-cupcake.md: engine/synthesis/mod.rs; global policies run first and stop the run on a block

## History
- 2026-11-16 b36: created from Cupcake
