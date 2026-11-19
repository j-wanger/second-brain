---
name: Put the must-hold rules first in the first-loaded file
kind: technique
attached_to:
  - {to: instruction-position-in-long-prompt, as: technique}
---
Put the few rules that must always hold first in the first-loaded instruction file, since bias toward early instructions is strongest in the middle density range; past about 300 instructions it flattens.

## Sources
- notes/items/arxiv-org-abs-2507-11538.md: the note's reading of section 4.6

## History
- 2026-11-16 b58: created from IFScale (arXiv 2507.11538)
- 2026-11-19 b169: moved from keep-loaded-context-small to instruction-position-in-long-prompt (consolidation): placing must-hold rules first uses where an instruction sits in a long prompt; position, not size
