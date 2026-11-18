---
name: "State how token counts sum, with cache breakdowns"
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
State explicitly how token counts sum, such as input tokens including cached tokens, and record cache-read and cache-write counts as separate breakdowns.

## Sources
- notes/items/opentelemetry-io-docs-specs-semconv-gen-ai-gen-ai-agent-spans.md: gen_ai.usage attributes
- sources/repos/open-telemetry__semantic-conventions-genai.md: docs/gen-ai/non-normative/token-metrics-design.md: cache_read, cache_write and reasoning counters are subsets of input and output tokens, and tokens with no modality breakdown go to an explicit unknown bucket so sums still equal the total (unmeasured)

## History
- 2026-11-17 b69: created from the OpenTelemetry GenAI agent span conventions
- 2026-11-18 b146: Sources line from the OpenTelemetry GenAI semantic conventions repo study
