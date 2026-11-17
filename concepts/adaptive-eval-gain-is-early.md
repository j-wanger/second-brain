---
name: Adaptive eval item choice adds little beyond a good prior
aliases: [adaptive testing, computerized adaptive testing]
kind: tradeoff
parent: null
hubs:
  - {hub: wasted-model-calls, role: primary}
  - {hub: misleading-scores, role: also}
relations:
  - {to: cost-beside-accuracy, type: supports, why: "an adaptive scheme earns its machinery only against random or uniform selection at the same budget"}
---
In evaluating an agent, a predicted ability prior saved about the first ten items; methods converged by about 40, and adaptive item choice showed no reliable gain over uniform sampling. Weigh adaptive machinery against that.

## Implementations
- notes/items/arxiv-org-abs-2604-00594.md: computerized adaptive testing picks the next task by Fisher information with a predicted ability as prior

## History
- 2026-11-17 b76: created from the agentic-benchmark IRT paper; no idea covered adaptive selection of eval items
- 2026-11-17 f-b76: statement reworded (verifier b76, logs 11731, 11755): the early saving is present before any item is chosen, so it is credited to the ability prior; uniform-query-competitive shows no adaptive rule beat uniform
