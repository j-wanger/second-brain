---
name: "Count only chunks present at the query's commit"
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
In a retrieval evaluation, each query carries the list of chunks present at its commit, and only those count as candidates, so later code cannot answer an earlier query.

## Sources
- notes/items/arxiv-org-abs-2606-11864.md: filtered_corpus_id in the eval code

## History
- 2026-11-16 b58: created from CORE-Bench (arXiv 2606.11864)
