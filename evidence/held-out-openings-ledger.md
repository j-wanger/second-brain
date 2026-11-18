---
name: Count each opening of a held-out set
kind: technique
attached_to:
  - {to: holdout-matches-the-claim, as: technique}
---
Keep an openings ledger per held-out task set: only the first counted opening is confirmatory, later ones are dev, and planning and CI refuse a run that would exceed the set's budget of openings.

## Sources
- sources/repos/garrytan__g-harness-evals.md: runner/heldout/openings.ts and docs/decisions.md

## History
- 2026-11-17 b126: created from the g-harness-evals repo study
