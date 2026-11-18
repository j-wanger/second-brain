---
name: Instruction-load decay takes three shapes by model class
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
As simultaneous keyword instructions grew, reasoning models held flat then fell past a threshold, mid models fell linearly, and small models fell to a 7-15% floor; llama-4-scout scored 54.4% at 50.

## Sources
- notes/items/arxiv-org-abs-2507-11538.md: section 4.4; keyword-inclusion task only, 2025 models
- sources/repos/distylai__distylai.github.io.md: results.csv shows llama-4-scout at 54.4 at 50 and 6.7 at 500; the README says reasoning models hold up best but vary more at extreme densities

## History
- 2026-11-16 b58: created from IFScale (arXiv 2507.11538)
- 2026-11-17 b122: Sources line from the IFScale repo note
