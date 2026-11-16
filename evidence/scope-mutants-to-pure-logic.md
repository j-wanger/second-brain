---
name: Keep shell-out code out of the mutant sweep so a survivor means a gap
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Leave modules that shell out of the mutation sweep and pull their pure logic into helpers that stay in scope, so a surviving mutant means a real unit-test gap.

## Sources
- notes/items/gh-trailofbits-coop.md: coop's .cargo/mutants.toml with cargo-mutants per file; read, not run

## History
- 2026-11-16 b24: created from coop
