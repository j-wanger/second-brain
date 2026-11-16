---
name: The most expensive model was rarely on the cost-accuracy frontier
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
Across 21,730 agent rollouts on 9 models and 9 benchmarks, the priciest model sat on the cost-accuracy frontier in only 1 of 9 benchmarks; more reasoning effort gave equal or lower accuracy in 21 of 36 combinations.

## Sources
- notes/items/arxiv-org-abs-2510-11977.md: Holistic Agent Leaderboard, about $40,000 of runs; scaffold choice also moved cost tenfold for a two-point accuracy gap

## History
- 2026-11-16 b16: created from the Holistic Agent Leaderboard
