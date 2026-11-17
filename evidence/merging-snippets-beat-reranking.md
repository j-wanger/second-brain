---
name: Merging overlapping snippets added more than reranking them
kind: finding
attached_to:
  - {to: reading-is-a-stage, as: evidence+}
---
In code-completion retrieval, merging overlapping same-file snippets alone added 3.3 exact-match points while BM25 reranking alone added 0.5; most of the gain came from removing repeated and cut-up context, not better ranking.

## Sources
- notes/items/arxiv-org-abs-2601-23254.md: GrepRAG Table 6 ablation; reranking's 0.5 significant by McNemar; next-line completion only

## History
- 2026-11-17 b80: created from GrepRAG
