---
name: Plant bugs with seeded syntax-tree transforms
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Apply about 17 syntax-tree transforms (invert if/else, flip operators, swap operands, change constants, remove a loop, condition or assignment), each with applicability tags and a minimum complexity, at a seeded likelihood.

## Sources
- notes/items/arxiv-org-abs-2504-21798.md: SWE-smith procedural modifiers; free; 40.2% yield; a 7B student trained on these resolved 8.6

## History
- 2026-11-16 b25: created from SWE-smith
