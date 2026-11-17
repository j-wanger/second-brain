---
name: Dropping the reranker or keeping one window cost raw retrieval points
kind: finding
attached_to:
  - {to: reading-is-a-stage, as: evidence-}
---
In raw-window memory retrieval, removing the cross-encoder reranker cut the score from 48.32 to 44.40 and keeping only the top window lost 11.73 points; top-120 lost 14.6 points, and top-k from 5 to 60 barely mattered.

## Sources
- notes/items/gh-litmeb-raw-rag.md: paper ablation as given in the README, not reproduced; the note adds that more depth is not always better
- conflicts with: top-one-memory-beat-top-four
- notes/items/arxiv-org-abs-2610-30755.md: table 5: no reranker cost 3.9 points, top-1 cost 11.7, top-120 cost 14.6; top-k 5 to 60 and chunk size 128 to 1024 barely mattered
- sources/repos/Litmeb__RAW-RAG.md: README: removing reranking 48.32 to 44.40, one item cost 11.73 points; single reader, no seeds stated

## History
- 2026-11-16 b60: created from the RAW-RAG repo study
- 2026-11-16 b64: Sources line from the RAW-RAG paper note
- 2026-11-17 f-b64: statement reworded (verifier b64, log 9982): 'here more retrieved material helped' dropped, since the paper's own ablation shows top-120 costing 14.6 points and top-k 5 to 60 barely mattering
- 2026-11-17 b98: Sources line from a second RAW-RAG repo study
