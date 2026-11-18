---
name: Rank models per query cluster by normalized accuracy and cost, above an accuracy floor
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
Embed and cluster past queries; in each cluster score every model by a weighted sum of min-max normalized accuracy and inverted normalized cost, give zero to models under a minimum accuracy, and route new queries by their cluster.

## Sources
- sources/repos/ynulihao__LLMRouterBench.md: baselines/AvengersPro/balance_cluster_router.py (unmeasured on its own)

## History
- 2026-11-18 b164: created from the LLMRouterBench repo study
