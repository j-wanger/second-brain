---
name: Version each evaluator's result series by rubric and judge model
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Give each evaluator a versioned identifier, incremented whenever its scoring semantics or rubric changes, and append provider:model to every model judge's identifier, so a changed judge starts a new result series instead of overwriting the old one.

## Sources
- sources/repos/Arize-ai__phoenix.md: evals/pxi/README.md, online evals over production traces (unmeasured)

## History
- 2026-11-17 b88: created from the Phoenix repo
