---
name: Pick the proposer model by a bandit that credits only improvement
kind: technique
attached_to:
  - {to: search-from-an-archive, as: technique}
  - {to: pick-proposer-model-by-gain, as: technique}
---
Treat each proposer model as a bandit arm rewarded by the child's score minus the larger of baseline and parent scores, floored at zero, so only improvements count. Choose by UCB1 with epsilon exploration; failed evaluations get the worst reward.

## Sources
- notes/items/gh-sakanaai-shinkaevolve.md: ShinkaEvolve's AsymmetricUCB (epsilon 0.2, decay 0.95); the note warns rotating proposer models confounds a change's effect with the model's when the model is meant to stay pinned

## History
- 2026-11-16 b23: created from the ShinkaEvolve repo
- 2026-11-17 b105: also attached to the new idea pick-proposer-model-by-gain, which covers choosing among proposer models
