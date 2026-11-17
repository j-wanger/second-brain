---
name: A land gate checks that stored receipts still prove the README's claims
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
The repository's own land gate runs a script asserting that the stored evaluation receipts still prove each claim the README makes, such as labels frozen before holdout and holdout AUC above 0.5.

## Sources
- notes/items/gh-acoyfellow-write-judge.md: gate.sh; sandbox block and allow must both be recorded

## History
- 2026-11-16 b66: created from write-judge
