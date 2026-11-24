---
name: Send independent pre-turn questions the moment a message arrives
aliases: [ask on arrival, one turn deadline]
kind: pattern
parent: null
theme: harness-engineering
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: precompute-before-the-question, type: overlaps, why: "shared: start work before the agent's turn needs it; differs: that one digests known context in idle time, this one launches the per-message questions in parallel at arrival"}
  - {to: overlap-tool-work-with-generation, type: overlaps, why: "shared: start slow work before the agent strictly needs it so waits overlap; differs: this one sends known independent questions at message arrival, that one overlaps tool calls with the model's own generation, including calls not yet confirmed"}
---
When several independent model questions must be answered before an agent's turn, send them all when the message arrives and count every wait from that arrival, so the pre-turn delay is the slowest question, not the sum.

## Implementations
- sources/repos/qybaihe__mu.md: memory, skill and capability-disclosure questions start at message arrival and the pre-turn hook only collects answers already in flight; shadow-mode decisions are logged in the background and never block (unmeasured)

## History
- 2026-11-18 f-fix-b155: created (verifier fix-b155, log 21039): the b151 store_gap said no idea covers cutting pre-turn latency by sending independent judge questions at message arrival, and f-b151 removed the only line it had been folded into, so the item was stored nowhere; PROCESS resolves such a gap as new
- 2026-11-24 b184: overlaps relation with overlap-tool-work-with-generation added (partial); statement unchanged
