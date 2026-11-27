---
name: Judge a model mix as a combination
aliases: [Self-MoA, mixture of agents, heterogeneous model ensembles, repeat the best model]
kind: tradeoff
parent: null
theme: harness-engineering
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: same-model-swarms-fail-together, type: contrasts, why: "shared: whether a multi-model component uses one model or several; differs: that one says copies of one model fail together, this one judges a model mix as a combination against simpler alternatives"}
  - {to: union-of-checkers-catches-more, type: overlaps, why: "shared: differently built members add something; differs: that one unions checkers' findings, this one aggregates or switches models toward one answer"}
  - {to: cost-beside-accuracy, type: supports, why: "a mixed system's gain is judged against suitable simpler alternatives at matched cost, where it can shrink"}
---
Different models can be combined in one system, by aggregating outputs or switching per step; a weaker member can pull the result down. Judge the combination on representative work against suitable simpler alternatives, such as repeatedly sampling one model.

## Implementations
- sources/web/arxiv-2502-00674.md: Self-MoA aggregates several samples of the single best model instead of outputs from different models

## Notes
- The aggregation result is single-turn generation, not tool-using agents; the switching results are on one coding benchmark. Diversity in the swarm study varied models, prompts and tools together.

## History
- 2026-11-24 b187: created in the b187 promotion pass from four independent sources (Self-MoA; the mini-swe-agent roulette post; AgentCARD; a heterogeneous-agent scaling study); closes hold log 23474. alternate-comparable-models-per-step, scoped to per-step switching in one run, now has this idea as parent.
- 2026-11-26 harness-engineering closeout: statement and name replaced per the owner's walkthrough answer on harness-engineering/6 (sources/owner/2026-11-26-walkthrough-harness-engineering-6-models-effort-and-limits.md); reviewer-accepted wording (review/harness-engineering-6-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
- 2026-11-26 harness-engineering closeout: metadata aligned with the approved harness-engineering decisions (review/harness-engineering-closeout-metadata-2026-11-26.json): relation why (to same-model-swarms-fail-together); relation why (to cost-beside-accuracy)
