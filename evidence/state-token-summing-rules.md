---
name: "State how token counts sum, with cache breakdowns"
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
State explicitly how token counts sum, such as input tokens including cached tokens, and record cache-read and cache-write counts as separate breakdowns.

## Sources
- notes/items/opentelemetry-io-docs-specs-semconv-gen-ai-gen-ai-agent-spans.md: gen_ai.usage attributes

## History
- 2026-11-17 b69: created from the OpenTelemetry GenAI agent span conventions
