---
name: Expand the tree only when evaluations to the 0.6 power reach the node count
kind: technique
attached_to:
  - {to: search-from-an-archive, as: technique}
---
Grow a search tree of agents sublinearly with evaluation budget: expand when n_task_evals ** 0.6 >= number of nodes, otherwise evaluate an existing node.

## Sources
- notes/items/arxiv-org-abs-2510-21614.md: HGM expand-or-evaluate rule
- notes/items/gh-metauto-ai-hgm.md: HGM repo: the UCB-Air rule for infinite-armed bandits, alpha 0.6

## History
- 2026-11-16 b62: created, from the Huxley-Godel Machine paper and code
