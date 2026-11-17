---
name: Model query rewriting lowered code retrieval
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Rewriting issue queries with a language model lowered repository retrieval: the fine-tuned 8B embedder dropped from 50.2 to 44.4 NDCG@10 on the broader-context level.

## Sources
- notes/items/arxiv-org-abs-2606-11864.md: Table 18; transfer to notes stores inferred

## History
- 2026-11-16 b58: created from CORE-Bench (arXiv 2606.11864)
