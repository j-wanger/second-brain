---
name: Blend a model bandit's reward with each model's cheapness
kind: technique
attached_to:
  - {to: pick-proposer-model-by-gain, as: technique}
---
Blend each proposer model's bandit score with a normalized cheapness score by one coefficient, 0 for reward only and 1 for cost only, and keep epsilon mass on the models that did not win.

## Sources
- sources/repos/SakanaAI__ShinkaEvolve.md: ShinkaEvolve's prioritization.py and cost_aware_coef; the docs warn a high coefficient under-samples stronger models; unmeasured

## History
- 2026-11-17 b105: created from the ShinkaEvolve repo study
