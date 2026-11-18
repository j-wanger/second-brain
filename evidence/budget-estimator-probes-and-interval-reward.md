---
name: Train a budget estimator on rollout probes with a coverage-gated reward
kind: technique
attached_to:
  - {to: agent-predicts-own-remaining-cost, as: technique}
---
Cut finished rollouts at turn 0 and every N turns; label each cut with the tokens later spent, or impossible if the run failed or overran the cap. Reward an interval only if it covers the truth, scaled by tightness.

## Sources
- sources/repos/mll-lab-nu__BAGEN.md: prepare_budget_probe.py and budget_probe_reward.py; covered intervals score 1 - width/actual weighted 1.8, a correct impossible 0.2, a scalar answer nothing (unmeasured here)

## History
- 2026-11-18 b142: created from the BAGEN repo study
- 2026-11-18 f-b142: verifier b142 (log 19314): attached to the new idea agent-predicts-own-remaining-cost instead of limits-outside-the-agent
