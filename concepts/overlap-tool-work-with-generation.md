---
name: Overlap tool work with generation only when authorized and safe
aliases: [speculative tool calls, asynchronous function calling, speculative actions]
kind: pattern
parent: null
theme: harness-engineering
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: send-pre-turn-questions-at-arrival, type: overlaps, why: "shared: start slow work before the agent strictly needs it so waits overlap; differs: that one sends known independent questions at message arrival, this one overlaps tool calls with the model's own generation, including unconfirmed calls already authorized and safe"}
---
Overlap tool calls with model generation when the expected benefit justifies the total cost. Start an unconfirmed call only when it is already authorized and safe even if never used; read-only or reversible alone is not enough.

## Implementations
- sources/repos/pydantic__pydantic-ai.md: Code Mode can start named side-effect-free tool calls while the model is still streaming the code; the docs warn read-only is not sufficient, since reading changing state early can give a different answer (unmeasured)
- sources/web/arxiv-2510-04371.md: a fast speculator guesses and pre-runs the agent's next action while the slow model decides; the authors limit speculation to cases where mispredictions are reversible (idempotent, reversible or sandboxed side effects)

## History
- 2026-11-24 b184: created; the b182 hold (pydantic-ai speculative tool calls) gained two independent sources (Speculative Actions, AsyncFC), so the overlap pattern and its reversible-only condition pass the admission test; overlaps send-pre-turn-questions-at-arrival
- 2026-11-26 harness-engineering closeout: statement and name replaced per the owner's walkthrough answer on harness-engineering/6 (sources/owner/2026-11-26-walkthrough-harness-engineering-6-models-effort-and-limits.md); reviewer-accepted wording (review/harness-engineering-6-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
- 2026-11-26 harness-engineering closeout: metadata aligned with the approved harness-engineering decisions (review/harness-engineering-closeout-metadata-2026-11-26.json): relation why (to send-pre-turn-questions-at-arrival)
