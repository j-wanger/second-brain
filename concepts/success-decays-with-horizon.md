---
name: Success falls with the number of dependent steps
aliases: [horizon decay, long-horizon degradation, per-step reliability compounds]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: own-unchecked-output-compounds, type: supports, why: "a chain of dependent steps with no per-step check is where an agent's unchecked errors compound"}
---
On a task that chains dependent steps, success falls fast as steps are added, often close to per-step reliability raised to the step count. A benchmark sampled at short horizons overstates success on long workflows.

## Implementations
- notes/items/arxiv-org-abs-2609-01660.md: four synthetic exact-oracle tasks run at horizons 2 to 32 with no per-step feedback; nine mostly older models

## History
- 2026-11-17 b77: created from the long-horizon degradation paper; no idea covered how success scales with the number of dependent steps
- 2026-11-17 b79: time-horizon-logistic-fit (technique) and high-reliability-horizon-much-shorter (evidence+) attached from the METR time horizon paper; statement unchanged
- 2026-11-17 b98: split-fractional-scores-for-logistic (technique) attached from the METR eval-analysis-public repo study; statement unchanged
