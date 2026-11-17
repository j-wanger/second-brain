---
name: Limit memory retrieval to items dated before the task
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
At test time, retrieve only memory items dated before the task being solved, so the store cannot hand the agent the answer; retrieve a wide set by embedding similarity and let a cross-encoder rerank decide the final top-k.

## Sources
- notes/items/arxiv-org-abs-2603-13258.md: MemCoder section 3.1; a date cutoff does not rule out recall from training data (inferred)
- notes/items/gh-litmeb-raw-rag.md: RAW-RAG drops chunks dated after the question, retrieves 128 candidates by cosine similarity and keeps the cross-encoder's top 15
- notes/items/arxiv-org-abs-2411-07091.md: bugbug review agent passes created_before the patch date in experiment mode so retrieval cannot see later comments (date cutoff only, no rerank)
- sources/repos/Litmeb__RAW-RAG.md: rag_adapter.py drops any window holding a turn dated after the question; 128 cosine candidates, cross-encoder keeps 15

## History
- 2026-11-16 b50: created from MemCoder
- 2026-11-16 b60: Sources line from RAW-RAG; statement unchanged
- 2026-11-17 b98: Sources line from a second RAW-RAG repo study
