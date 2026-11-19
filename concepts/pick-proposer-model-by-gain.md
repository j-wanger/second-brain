---
name: Pick each proposal's model by the gains its past proposals earned
aliases: [proposer-model bandit, mutation-model routing, LLM ensemble bandit]
kind: pattern
parent: null
theme: improving-the-harness
hubs:
  - {hub: self-improvement-stalls, role: primary}
  - {hub: wasted-model-calls, role: also}
relations:
  - {to: search-from-an-archive, type: supports, why: "both steer one search loop: the archive decides which parent is changed, this decides which model writes the change"}
  - {to: alternate-comparable-models-per-step, type: contrasts, why: "there models switch at random or in turn within one run; here the choice follows the gains each model's past proposals earned"}
---
When a search can call several proposer models, pick the model for each proposal by a bandit rewarded only by the improvements its past proposals made, optionally blended with cost, rather than one fixed model or a uniform mix.

## Implementations
- bound: notes/items/gh-sakanaai-shinkaevolve.md: where a search must credit gains to the changes it tries, rotating the proposer model confounds a change's effect with the model's; there the model stays pinned

## History
- 2026-11-17 b105: created from the ShinkaEvolve repo study; the b16 verifier found no idea covering choice among proposer models, and asymmetric-bandit-over-mutators and weighted-parents-and-bandit-beat-greedy sat on search-from-an-archive, which picks parents, not models
