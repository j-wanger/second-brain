---
name: Memory papers often omit the raw-retrieval baseline
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
A survey of agent memory papers found they mostly compare against other memory systems, and naive retrieval over raw history is often left out or under-specified as a baseline.

## Sources
- notes/items/arxiv-org-abs-2610-34073.md: Memory Tax paper, Appendix B.2 survey; no counts given in the note
- notes/items/arxiv-org-abs-2610-30755.md: appendix E reviews 14 prior memory papers; the authors suspected their RAG baselines were weak (chunks too large, top-k too low, no reranker)

## History
- 2026-11-16 f-b40: created from the Memory Tax paper (verifier b40, missed item)
- 2026-11-16 b64: Sources line from the RAW-RAG paper note
- 2026-11-19 b168: attached to memory-must-beat-raw-history as evidence+ (promotion pass): published memory gains mostly lack the raw-history comparison the idea requires
- 2026-11-19 f-b168: verifier b168 (log 22425): detached from memory-must-beat-raw-history: the omitted baseline is retrieval over raw history, not sending the raw history whole; kept on ablation-ladder
