---
name: Show the trivial baseline beside a score on skewed data
aliases: [majority-class baseline, all-positive baseline]
kind: principle
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: deterministic-baseline-first, type: supports, why: "the trivial rule is the first baseline a model step must beat"}
---
When one label dominates the data, a classifier can score high accuracy or F1 by always giving that label. Print the score of that trivial answer beside every rate.

## Implementations
- notes/items/arxiv-org-abs-2602-05465.md: a flaky-test study prints all-flaky and random baselines beside each model's score, and reports MCC

## History
- 2026-11-16 b12: created from the LLM flaky-test classification study; no idea names the trivial predictor on skewed data (cost-beside-accuracy's baselines are budget-matched systems)
