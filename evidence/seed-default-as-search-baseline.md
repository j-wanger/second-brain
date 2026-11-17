---
name: "Score the unchanged program first as the search baseline"
kind: technique
attached_to:
  - {to: regularize-search-moves, as: technique}
---
Evaluate the unchanged default program first and seed its score into the search, so every variant is compared against it.

## Sources
- notes/items/arxiv-org-abs-2406-11695.md: Sections 3.2, 4.3

## History
- 2026-11-16 b55: created, from the MIPRO paper note
