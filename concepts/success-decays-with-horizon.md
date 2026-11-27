---
name: "Success can fall with the number of dependent steps"
aliases: [horizon decay, long-horizon degradation, per-step reliability compounds]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: "own-unchecked-output-compounds", type: "supports", why: "a chain of dependent steps is one place an agent's unchecked errors can compound"}
---
On tasks chaining dependent steps, success fell as steps were added in one synthetic study, close to a geometric decline in most cells. Test the longer workflows the product needs rather than extrapolating from short tasks; no universal law follows.

## Implementations
- notes/items/arxiv-org-abs-2609-01660.md: four synthetic exact-oracle tasks run at horizons 2 to 32 with no per-step feedback; nine mostly older models

## History
- 2026-11-17 b77: created from the long-horizon degradation paper; no idea covered how success scales with the number of dependent steps
- 2026-11-17 b79: time-horizon-logistic-fit (technique) and high-reliability-horizon-much-shorter (evidence+) attached from the METR time horizon paper; statement unchanged
- 2026-11-17 b98: split-fractional-scores-for-logistic (technique) attached from the METR eval-analysis-public repo study; statement unchanged
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/2 (sources/owner/2026-11-26-walkthrough-evaluation-2-task-difficulty.md; review/evaluation-2-idea-rewordings-2026-11-27.md); relation why (to own-unchecked-output-compounds) revised per evaluation/2 (sources/owner/2026-11-26-walkthrough-evaluation-2-task-difficulty.md; review/evaluation-2-metadata-2026-11-27.json); Atlas recording at the evaluation theme closeout.
