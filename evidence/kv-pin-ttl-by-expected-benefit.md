---
name: Keep an agent's serving-side KV cache across a tool call for a TTL set by expected net benefit
kind: technique
attached_to:
  - {to: warm-cache-only-when-it-pays, as: technique}
---
When an agent pauses for a tool call, a serving scheduler pins its KV cache for a TTL that maximises expected net benefit, weighing reuse against the GPU memory it occupies, from past tool-call durations.

## Sources
- sources/web/arxiv-2511-02230.md: serving-side scheduler for ReAct-style tool-interleaving agents on self-hosted models, not provider prompt caching; assumes a waiting queue exists

## History
- 2026-11-24 b184: created; technique on warm-cache-only-when-it-pays: the same keep-only-if-the-expected-saving-pays rule, applied to serving KV cache across a tool wait instead of a provider prompt-cache refresh
