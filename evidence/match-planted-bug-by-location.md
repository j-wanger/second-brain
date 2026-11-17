---
name: Match a reviewer's hit on a planted bug by file and hunk
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Seed a diff with planted bugs and count a reviewer hit when the finding names the planted file and a line inside the planted hunk, matched by code instead of a model judge; count each planted bug.

## Sources
- notes/items/arxiv-org-abs-2611-02566.md: the note's proposal, inferred to work for small modules with known bug locations

## History
- 2026-11-16 b43: created from CR-Bench-v2
