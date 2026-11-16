---
name: Lint feedback after edits hurt open models while test feedback helped all
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence-}
---
Lint output after each edit lowered an open model's pass rate (DeepSeek-V2.5 16.6 to 11.6), while test-failure output helped every model it was tried on.

## Sources
- notes/items/gh-commit-0-commit0.md: Commit0 paper, lite split

## History
- 2026-11-16 b14: created from Commit0
- 2026-11-16 f-b14: evidence+ link to scaffolding-expires-with-the-model removed (verifier b14: lint feedback hurt the weaker open model and slightly helped Claude, the opposite of an aid that constrains a stronger model); kept as evidence- on feedback-names-the-failure
