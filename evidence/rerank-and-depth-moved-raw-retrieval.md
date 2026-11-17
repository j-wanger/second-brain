---
name: Dropping the reranker or keeping one window cost raw retrieval points
kind: finding
attached_to:
  - {to: reading-is-a-stage, as: evidence-}
---
In raw-window memory retrieval, removing the cross-encoder reranker cut the score from 48.32 to 44.40, and keeping only the top window lost 11.73 points: here more retrieved material helped.

## Sources
- notes/items/gh-litmeb-raw-rag.md: paper ablation as given in the README, not reproduced; the note adds that more depth is not always better
- conflicts with: top-one-memory-beat-top-four

## History
- 2026-11-16 b60: created from the RAW-RAG repo study
