---
name: Picking eval items adaptively saves runs mainly at the start
aliases: [adaptive testing, computerized adaptive testing]
kind: tradeoff
parent: null
hubs:
  - {hub: wasted-model-calls, role: primary}
  - {hub: misleading-scores, role: also}
relations:
  - {to: cost-beside-accuracy, type: supports, why: "an adaptive scheme earns its machinery only against random or uniform selection at the same budget"}
---
Choosing the next evaluation item by what it would tell about an agent cuts the items needed early on, but random selection catches up within tens of items. Weigh the machinery against that short window.

## Implementations
- notes/items/arxiv-org-abs-2604-00594.md: computerized adaptive testing picks the next task by Fisher information with a predicted ability as prior

## History
- 2026-11-17 b76: created from the agentic-benchmark IRT paper; no idea covered adaptive selection of eval items
