---
name: A reranker helped short requirements and hurt long ones
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
---
Adding a cross-encoder reranker to hybrid retrieval raised C@5 on vague requirements (0.809 vs 0.730) but cut it on precise ones (0.573 vs 0.798); reranking only requirements of 30 words or fewer matched the best on both.

## Sources
- sources/repos/SohailTSM__Requirements-as-the-Oracle.md: decision log D-78; 106 requirements, non-auth operations, offline retrieval metrics; the 30-word threshold was chosen on one service

## History
- 2026-11-17 b105: created from the Requirements-as-the-Oracle repo study
