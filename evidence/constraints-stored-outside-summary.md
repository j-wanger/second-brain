---
name: Constraints kept outside the summary survived compaction
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
Compactors kept 17% of side constraints; storing constraints outside the summary and re-appending them lifted retention above 90%.

## Sources
- notes/items/neurips-cc-virtual-2026-176245.md: "Lost in Context Compaction" (arXiv 2608.11242), cited and checked by the note

## History
- 2026-11-16 b12: created from the instruction-survival compaction study
