---
name: An incomplete candidate blocks the batch instead of ranking on partial scores
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
When ranking candidates over a scope, mark any candidate with a missing cell incomplete and block the batch from advancing, rather than ranking it on the cells it has.

## Sources
- notes/items/gh-rsi-gear-gear.md: Gear's complete_scope_mean in evidence.py; unmeasured

## History
- 2026-11-16 b23: created from Gear
