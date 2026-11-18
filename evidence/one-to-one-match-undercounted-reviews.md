---
name: One-to-one matching undercounted reviewers that bundle issues
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Model reviewers often raise several distinct problems in one comment; one-to-one matching credited such a comment once, so matches and recall were systematically undercounted. Scores under one-to-one and one-to-many matching are not comparable.

## Sources
- sources/repos/alibaba__aacr-bench.md: metric-migration doc; repeatedly observed by the benchmark authors, no count given

## History
- 2026-11-17 b112: created from the aacr-bench repo study
