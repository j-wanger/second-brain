---
name: Mix different models only when they are of comparable quality
aliases: [Self-MoA, mixture of agents, heterogeneous model ensembles, repeat the best model]
kind: tradeoff
parent: null
theme: harness-engineering
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: same-model-swarms-fail-together, type: contrasts, why: "shared: whether a multi-model component uses one model or several; differs: that one says copies of one model fail together, this one bounds the gain from diversity to members of comparable quality"}
  - {to: union-of-checkers-catches-more, type: overlaps, why: "shared: differently built members add something; differs: that one unions checkers' findings, this one aggregates or switches models toward one answer"}
  - {to: cost-beside-accuracy, type: supports, why: "a mixed system's gain is judged against the best single model at matched cost, where it can shrink"}
---
Combine different models in one system, by aggregating their outputs or switching per step, only when they are of comparable quality; a weaker member pulls the result down, so otherwise sample the best model repeatedly.

## Implementations
- sources/web/arxiv-2502-00674.md: Self-MoA aggregates several samples of the single best model instead of outputs from different models

## Notes
- The aggregation result is single-turn generation, not tool-using agents; the switching results are on one coding benchmark. Diversity in the swarm study varied models, prompts and tools together.

## History
- 2026-11-24 b187: created in the b187 promotion pass from four independent sources (Self-MoA; the mini-swe-agent roulette post; AgentCARD; a heterogeneous-agent scaling study); closes hold log 23474. alternate-comparable-models-per-step, scoped to per-step switching in one run, now has this idea as parent.
