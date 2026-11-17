---
name: Pick items nearest each stratum's mean trajectory embedding
kind: technique
attached_to:
  - {to: subset-stratified-by-past-outcome, as: technique}
---
Inside each past-outcome group, take the k items whose pooled trajectory embeddings lie nearest the group's mean embedding; the pick is deterministic.

## Sources
- notes/items/arxiv-org-abs-2609-24928.md: selection/algorithms.py centroid; steps embedded as action and result, pooled per trajectory

## History
- 2026-11-17 b77: created from the subset selection paper
