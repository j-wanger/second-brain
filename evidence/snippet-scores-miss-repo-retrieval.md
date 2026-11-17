---
name: Snippet-search scores weakly predicted repository retrieval
kind: finding
attached_to:
  - {to: holdout-matches-the-claim, as: evidence+}
---
Qwen3-Embedding-8B scored 71.7/96.9 NDCG@10/Recall@100 on snippet search but 20.3/48.0 retrieving issue edit sites in repositories; fine-tuning a 0.6B embedder on 53K in-domain PR queries raised it from 17.0/45.5 to 26.5/59.4.

## Sources
- notes/items/arxiv-org-abs-2606-11864.md: section 4.4 and Table 17; the authors call the prediction moderate

## History
- 2026-11-16 b58: created from CORE-Bench (arXiv 2606.11864)
