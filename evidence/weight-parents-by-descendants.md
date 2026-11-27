---
name: "Weighting a parent by its descendants' results is one option beside its own score"
kind: technique
attached_to:
  - {to: search-from-an-archive, as: technique}
---
A candidate's own benchmark score weakly predicted how good its self-modified descendants would be; one design weights parents by their lineage's pooled results instead, an option rather than a rule.

## Sources
- notes/items/arxiv-org-abs-2510-21614.md: the Huxley-Godel Machine scores each agent by pooling the 0/1 task results of it and all its descendants and Thompson-samples the parent to expand from them
- bound: notes/items/arxiv-org-abs-2510-21614.md: pooling weights a lineage by its evaluation volume, so heavily evaluated lineages dominate, and with few evaluations the pooled numbers are thin and noisy (the note's caution)
- notes/items/gh-metauto-ai-hgm.md: the HGM repo, a DGM fork, ranks a parent by pooled clade outcomes because an agent's score does not predict whether its children will be better
- bound: notes/items/gh-metauto-ai-hgm.md: pooled clade outcomes mix different agents and unpaired random task subsets, so they suit an exploration prior for whom to mutate, not a promotion signal in a paired test

## History
- 2026-11-18 c: demoted from idea weight-parents-by-descendants: 'Weight parents by the pooled results of their lineage' is a specific weighting for 'draw parents from it, weighting good and little-explored ones'; the HGM paper and its repo count as one source.
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/3 (sources/owner/2026-11-27-walkthrough-improving-the-harness-3-search-and-learning.md; review/improving-the-harness-3-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
