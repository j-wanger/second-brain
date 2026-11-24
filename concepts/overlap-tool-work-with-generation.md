---
name: Overlap tool calls with model generation, speculating only where a wrong start is harmless
aliases: [speculative tool calls, asynchronous function calling, speculative actions]
kind: pattern
parent: null
theme: harness-engineering
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: send-pre-turn-questions-at-arrival, type: overlaps, why: "shared: start slow work before the agent strictly needs it so waits overlap; differs: that one sends known independent questions at message arrival, this one overlaps tool calls with the model's own generation, including calls not yet confirmed"}
---
Overlap tool calls with model generation instead of making each wait for the other. Start a call the model has not yet confirmed only when running it early, wrongly or never used does no harm.

## Implementations
- sources/repos/pydantic__pydantic-ai.md: Code Mode can start named side-effect-free tool calls while the model is still streaming the code; the docs warn read-only is not sufficient, since reading changing state early can give a different answer (unmeasured)
- sources/web/arxiv-2510-04371.md: a fast speculator guesses and pre-runs the agent's next action while the slow model decides; the authors limit speculation to cases where mispredictions are reversible (idempotent, reversible or sandboxed side effects)

## History
- 2026-11-24 b184: created; the b182 hold (pydantic-ai speculative tool calls) gained two independent sources (Speculative Actions, AsyncFC), so the overlap pattern and its reversible-only condition pass the admission test; overlaps send-pre-turn-questions-at-arrival
