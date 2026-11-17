---
name: Pick eval anchors by clustering items on past results
kind: technique
attached_to:
  - {to: anchor-subset-predicts-full-eval, as: technique}
---
Cluster items by their correctness vectors across past models, or by item-response embeddings, with K-means; keep each centroid's nearest item, weighted by its cluster's size.

## Sources
- notes/items/arxiv-org-abs-2402-14992.md: tinyBenchmarks section 3 and 4.1

## History
- 2026-11-17 b78: created from tinyBenchmarks
