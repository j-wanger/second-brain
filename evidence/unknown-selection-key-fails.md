---
name: A re-check naming an unknown key fails instead of passing empty
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
When the agent re-checks a selection of items by key and a key matches nothing, exit non-zero with a warning naming it, rather than report an empty selection as all clear.

## Sources
- sources/repos/mizchi__mutator.md: packages/cli/src/cli.ts --only; added after an agent trial (unmeasured)

## History
- 2026-11-18 b142: created from the mutator repo study
