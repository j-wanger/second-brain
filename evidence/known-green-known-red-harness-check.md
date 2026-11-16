---
name: Score a known-green and a known-red control before any model run
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Before any model runs, score the harness on one control that must pass in full and one that must fail in full, such as the hidden suite (46/46) and the visible suite (0/46).

## Sources
- notes/items/arxiv-org-abs-2610-28667.md: the study's pre-run validation; the note proposes the same for flake records

## History
- 2026-11-16 b27: created from the independent verifier study
