---
name: Score guided actions against the same generation's random slots
kind: technique
attached_to:
  - {to: search-memory-as-tested-factors, as: technique}
---
Z-score each guided action's reward against the same generation's random slots, adjusting against a contemporaneous baseline rather than guaranteeing drift is removed, and keep 40-60% of slots random every generation as an exploration floor.

## Sources
- notes/items/arxiv-org-abs-2610-29303.md: ExpEvolve Sec. 4.2 (UCB bandit over actions)

## History
- 2026-11-16 b19: created from ExpEvolve
- 2026-11-27 improving-the-harness closeout: statement revised per improving-the-harness/3 (sources/owner/2026-11-27-walkthrough-improving-the-harness-3-search-and-learning.md; review/improving-the-harness-3-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
