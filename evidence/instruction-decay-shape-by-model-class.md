---
name: Instruction-load decay takes three shapes by model class
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
As simultaneous keyword instructions grew, reasoning models held flat then fell past a threshold, mid models fell linearly, and small models fell to a 7-15% floor; llama-4-scout scored 54.4% at 50.

## Sources
- notes/items/arxiv-org-abs-2507-11538.md: section 4.4; keyword-inclusion task only, 2025 models

## History
- 2026-11-16 b58: created from IFScale (arXiv 2507.11538)
- 2026-11-17 b122: Sources line from the IFScale repo note
- 2026-11-17 f-b122: verifier b122 (log 16948): IFScale repo Sources line removed; the paper note already backs this decay-shape finding, and llama-4-scout 54.4 at 50 is already in the statement
