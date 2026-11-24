---
name: Retrieve wide, then rerank only the top k
kind: technique
attached_to:
  - {to: hybrid-retrieval, as: technique}
---
Let a first-stage retriever return candidates, then re-score only the top k by first-stage score with a cross-encoder reading the query beside each item's title and text.

## Sources
- sources/repos/beir-cellar__beir.md: beir/reranking/rerank.py re-scores the top_k first-stage hits on query and title-plus-text pairs (unmeasured)

## History
- 2026-11-17 b116: created from the BEIR repo note
- 2026-11-23 b177: llm-rerank-of-lexical-shortlist-lifted-mrr (finding) attached to this technique
