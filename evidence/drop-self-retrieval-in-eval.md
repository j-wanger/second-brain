---
name: Drop self-retrieved items when scoring retrieval
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
When scoring retrieval, drop by default any retrieved item whose id equals the query's id, so a corpus that holds the query cannot raise the score by returning it.

## Sources
- sources/repos/beir-cellar__beir.md: beir/retrieval/evaluation.py, ignore_identical_ids defaults to true (unmeasured)

## History
- 2026-11-17 b116: created from the BEIR repo note
