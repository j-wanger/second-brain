---
name: Mutants that were already red or did not apply are not counted
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Grade a test by mutating its subject: green then red counts as killed. A test already red before the mutation, or a mutation that did not apply, is inconclusive and left out of the count.

## Sources
- notes/items/gh-reticlehq-reticle.md: open-verification vocabulary/mutation.ts; unmeasured

## History
- 2026-11-16 b47: created from the Reticle study
