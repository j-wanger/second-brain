---
name: An agent forecasts its own remaining cost and alerts before overrunning
aliases: [budget-aware agent, budget as a control signal]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations:
  - {to: limits-outside-the-agent, type: contrasts, why: "shared: both govern an agent's spend; differs: there the budget is held by something the agent cannot change, here the agent itself predicts bounds on its remaining cost while it works"}
---
Treat the budget as a signal the agent uses while it works, not only a cost measured afterward: it predicts bounds on its remaining cost and raises an alert when the task is unlikely to finish within budget.

## Implementations
- sources/repos/mll-lab-nu__BAGEN.md: a benchmark and training pipeline for budget-aware agents asks a model, from rollout prefixes, whether the task can still finish within a token budget and how much more it needs (unmeasured here)

## History
- 2026-11-18 f-b142: created from the BAGEN repo study (verifier b142, log 19314): the b142 resolver's store_gap said no idea states that an agent should predict its own remaining cost, so the outcome is new; budget-estimator-probes-and-interval-reward (technique) moved here from limits-outside-the-agent; agents-optimistic-about-own-budget attached as evidence-
