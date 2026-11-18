---
name: "Weight a parent by its descendants' results, not its own score"
kind: technique
attached_to:
  - {to: search-from-an-archive, as: technique}
---
Its own benchmark score weakly predicts how good its self-modified descendants will be. Weight parents by the pooled results of their lineage instead.

## Sources
- notes/items/arxiv-org-abs-2510-21614.md: the Huxley-Godel Machine scores each agent by pooling the 0/1 task results of it and all its descendants and Thompson-samples the parent to expand from them
- bound: notes/items/arxiv-org-abs-2510-21614.md: pooling weights a lineage by its evaluation volume, so heavily evaluated lineages dominate, and with few evaluations the pooled numbers are thin and noisy (the note's caution)
- notes/items/gh-metauto-ai-hgm.md: the HGM repo, a DGM fork, ranks a parent by pooled clade outcomes because an agent's score does not predict whether its children will be better
- bound: notes/items/gh-metauto-ai-hgm.md: pooled clade outcomes mix different agents and unpaired random task subsets, so they suit an exploration prior for whom to mutate, not a promotion signal in a paired test

## History
- 2026-11-18 c: demoted from idea weight-parents-by-descendants: 'Weight parents by the pooled results of their lineage' is a specific weighting for 'draw parents from it, weighting good and little-explored ones'; the HGM paper and its repo count as one source.
