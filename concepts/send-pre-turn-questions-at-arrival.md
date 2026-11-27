---
name: Independent pre-turn questions can go out together on arrival
aliases: [ask on arrival, one turn deadline]
kind: pattern
parent: null
theme: harness-engineering
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: precompute-before-the-question, type: overlaps, why: "shared: start work before the agent's turn needs it; differs: that one digests known context in idle time, this one launches the per-message questions in parallel at arrival"}
  - {to: overlap-tool-work-with-generation, type: overlaps, why: "shared: start slow work before the agent strictly needs it so waits overlap; differs: this one sends known independent questions at message arrival, that one overlaps tool calls with the model's own generation, including unconfirmed calls already authorized and safe"}
---
When several independent model questions must be answered before an agent's turn, sending them together on arrival can cut the delay to the slowest one; do it when the benefit justifies the cost, counting every wait from arrival.

## Implementations
- sources/repos/qybaihe__mu.md: memory, skill and capability-disclosure questions start at message arrival and the pre-turn hook only collects answers already in flight; shadow-mode decisions are logged in the background and never block (unmeasured)
- sources/web/docs-nvidia-com-nemo-guardrails-v0-22-0-configure-guardrails-yaml-schema-guardra.md: NeMo Guardrails can run two or more independent input or output rails in parallel, without shared state dependencies, to improve latency and throughput (unmeasured)
- bound: sources/web/docs-nvidia-com-nemo-guardrails-v0-22-0-configure-guardrails-yaml-schema-guardra.md: the docs warn that for CPU-bound rails parallel execution might not improve performance and can add overhead (unmeasured)

## History
- 2026-11-18 f-fix-b155: created (verifier fix-b155, log 21039): the b151 store_gap said no idea covers cutting pre-turn latency by sending independent judge questions at message arrival, and f-b151 removed the only line it had been folded into, so the item was stored nowhere; PROCESS resolves such a gap as new
- 2026-11-24 b184: overlaps relation with overlap-tool-work-with-generation added (partial); statement unchanged
- 2026-11-24 b188: NeMo Guardrails parallel rails added as a second, independent implementation, with its CPU-bound bound; statement unchanged
- 2026-11-26 harness-engineering closeout: statement and name replaced per the owner's walkthrough answer on harness-engineering/6 (sources/owner/2026-11-26-walkthrough-harness-engineering-6-models-effort-and-limits.md); reviewer-accepted wording (review/harness-engineering-6-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
- 2026-11-26 harness-engineering closeout: metadata aligned with the approved harness-engineering decisions (review/harness-engineering-closeout-metadata-2026-11-26.json): relation why (to overlap-tool-work-with-generation)
