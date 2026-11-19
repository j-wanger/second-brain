---
name: A context-savings ratio moved from 56% to 95.4% by what it counted
kind: finding
attached_to:
  - {to: state-the-score-definition, as: evidence+}
---
Counting all hook-captured bytes on both sides of a context-savings ratio gave 56%; counting only bytes that would have entered context gave 95.4%. Duplicate copies of one instruction file made up most stored bytes.

## Sources
- sources/repos/mksglu__context-mode.md: docs/adr/0004; one reporter's machine; 496 copies of the same file; a change of metric, not of behaviour

## History
- 2026-11-18 b142: created from the context-mode repo study
- 2026-11-19 b169: moved from check-the-scoring-instrument to state-the-score-definition (consolidation): member of the new idea state-the-score-definition
