---
name: "Reject a planted bug that equals a standard tool's mutant"
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
List every mutant a standard mutation tool would make, with location and replacement, without running tests; reject a planted bug whose normalized syntax-tree diff equals any of them.

## Sources
- notes/items/gh-stryker-mutator-stryker-js.md: proposed from the StrykerJS instrumenter API; not run

## History
- 2026-11-16 b28: created, from StrykerJS
