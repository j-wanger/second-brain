---
name: Score how each hidden requirement surfaced
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
aliases: [proactivity score, resolved / elicited / revealed, hidden intent]
---
The planted items are requirements left out of the request. Each is scored by how it surfaced: met unasked, drawn out by a targeted question, or told by the user. Finishing the work and finding unstated needs come apart.

## Sources
- notes/items/arxiv-org-abs-2605-14678.md: pi-Bench hides intents per task; a simulated user checks each turn for resolved, then elicited, else reveals the first unmet one
- notes/items/gh-affaan-m-ecc.md: a simulated user holds the deciding fact in a hidden intent file, discloses only what is asked, and reports which fact ids it disclosed
- sources/repos/Simplified-Reasoning__Pi-Bench.md: the repo's user_agent.py runs the per-turn state machine; intents surfaced only by the user do not count, and a task depending on earlier sessions pools their counts

## History
- 2026-11-15 b3: created from pi-Bench as a child of planted-ground-truth
- 2026-11-16 s2: moved from concepts/ to evidence/ as a technique attached to planted-ground-truth (hub review v2, signed off); hub links and concept relations dropped
- 2026-11-16 b20: Sources line from ECC's GateGuard evaluation
- 2026-11-17 b105: Sources line from the Pi-Bench repo study
