---
name: Invert an instruction-following benchmark to test file maintenance
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Test instruction-file maintenance by inverting an instruction-following benchmark: each item's instructions become the known minimum set, its verifiers become hidden checks, and the maintainer sees only vague complaints.

## Sources
- notes/items/arxiv-org-abs-2608-11095.md: Section 4, IFEval inverted

## History
- 2026-11-16 b61: created from arXiv 2608.11095
