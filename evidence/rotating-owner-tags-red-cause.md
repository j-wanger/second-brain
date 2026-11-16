---
name: A rotating owner tags each red pipeline with one cause
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
A weekly rotating owner tags each red main pipeline with exactly one cause from a fixed list: build, deterministic test, flaky test or infrastructure.

## Sources
- notes/items/mediatum-ub-tum-de-doc-1730194-1730194-pdf.md: the pipeline officer; the note proposes deriving the tag from the failing step and the rerun result with no person

## History
- 2026-11-16 b39: created from the flaky-test cost case study
