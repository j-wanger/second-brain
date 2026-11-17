---
name: Matching failure signatures to past flakes mislabels true failures
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence-}
---
Matching each failure's signature against labelled past failures labelled flakes at about 81% precision, 46% recall and 94% specificity, but 8,587 true failures matched flake signatures, and per project precision fell to 0%.

## Sources
- notes/items/arxiv-org-abs-2401-15788.md: RQ2, Table III, rates computed from the totals; true failures are mutants, which likely differ more from flakes than real regressions

## History
- 2026-11-17 b82: created from the flaky failure classifier evaluation (arXiv 2401.15788)
