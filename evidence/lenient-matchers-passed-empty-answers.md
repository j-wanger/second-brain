---
name: Substring matching and an unvalidated judge passed bad answers
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
On WebArena, substring match ignored extra content in an answer, and the model judge accepted empty answers on N/A tasks.

## Sources
- notes/items/arxiv-org-abs-2507-02825.md: ABC Section 5; observed, no rate given

## History
- 2026-11-16 b26: created from the ABC checklist paper
