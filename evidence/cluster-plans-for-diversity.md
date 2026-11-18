---
name: Keep a few diverse plans by clustering sampled ones
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
Sample many natural-language plans at nonzero temperature, embed them, cluster with k-means++ (k=3) and keep the plan nearest each centroid as a short queue of different approaches.

## Sources
- notes/items/arxiv-org-abs-2409-05001.md: Sec 3.2; not ablated against asking for three different plans in one prompt
- sources/repos/nju-websoft__PairCoder.md: generate_possible_solutions.py; num_clusters 3, max_plan_attempts 3

## History
- 2026-11-16 b49: created from PairCoder
- 2026-11-18 b144: Sources line from the PairCoder repo
