---
name: At repository level, small embedders scored at or below BM25
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Retrieving the code an issue needs edited, BM25 scored 13.0/38.8 NDCG@10/Recall@100, bge-m3 4.6/18.3 and Qwen3-Embedding-8B 20.3/48.0; recall fell most in large, dense repositories.

## Sources
- notes/items/arxiv-org-abs-2606-11864.md: Table 17, Level 2; BM25 had no camelCase or snake_case splitting, so the embedding margin is probably overstated; not tested on small markdown stores

## History
- 2026-11-16 b58: created from CORE-Bench (arXiv 2606.11864)
