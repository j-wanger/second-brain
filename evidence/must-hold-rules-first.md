---
name: Put the must-hold rules first in the first-loaded file
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Put the few rules that must always hold first in the first-loaded instruction file, since bias toward early instructions is strongest in the middle density range; past about 300 instructions it flattens.

## Sources
- notes/items/arxiv-org-abs-2507-11538.md: the note's reading of section 4.6

## History
- 2026-11-16 b58: created from IFScale (arXiv 2507.11538)
