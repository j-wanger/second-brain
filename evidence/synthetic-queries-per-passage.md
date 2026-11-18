---
name: Generate queries from passages to label retrieval
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
Build retrieval eval or training data by having a model write several queries per passage with nucleus sampling; each passage becomes the relevant item for the queries written from it.

## Sources
- sources/repos/beir-cellar__beir.md: beir/generation/generate.py writes generated qrels (unmeasured)

## History
- 2026-11-17 b116: created from the BEIR repo note
