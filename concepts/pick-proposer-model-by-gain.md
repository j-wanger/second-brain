---
name: "A bandit over past gains is one way to pick each proposal's model"
aliases: [proposer-model bandit, mutation-model routing, LLM ensemble bandit]
kind: pattern
parent: null
theme: improving-the-harness
hubs:
  - {hub: self-improvement-stalls, role: primary}
  - {hub: wasted-model-calls, role: also}
relations:
  - {to: search-from-an-archive, type: supports, why: "both can steer one search loop: where an archive is used it decides which parent is changed, this decides which model writes the change"}
  - {to: alternate-comparable-models-per-step, type: contrasts, why: "there models switch at random or in turn within one run; here the choice follows the gains each model's past proposals earned"}
---
When a search can call several proposer models, a bandit rewarded by past improvements, optionally blended with cost, is one way to choose each proposal's model; win rate alone can reflect easier opportunities or noise.

## Implementations
- bound: notes/items/gh-sakanaai-shinkaevolve.md: where a search must credit gains to the changes it tries, rotating the proposer model confounds a change's effect with the model's; there the model stays pinned

## History
- 2026-11-17 b105: created from the ShinkaEvolve repo study; the b16 verifier found no idea covering choice among proposer models, and asymmetric-bandit-over-mutators and weighted-parents-and-bandit-beat-greedy sat on search-from-an-archive, which picks parents, not models
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/3 (sources/owner/2026-11-27-walkthrough-improving-the-harness-3-search-and-learning.md; review/improving-the-harness-3-idea-rewordings-2026-11-27.md); relation why (to search-from-an-archive) revised per improving-the-harness/3 (sources/owner/2026-11-27-walkthrough-improving-the-harness-3-search-and-learning.md; review/improving-the-harness-3-metadata-2026-11-27.json); Atlas recording at the improving-the-harness theme closeout.
