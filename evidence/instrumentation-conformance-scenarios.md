---
name: "Check instrumentation against a mock model, with expected violations listed"
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Run each instrumented library against a mock model server in fixed scenarios, compare its spans with the conventions, and list expected violations with reasons.

## Sources
- notes/items/opentelemetry-io-docs-specs-semconv-gen-ai-gen-ai-agent-spans.md: reference/scenarios/*/conformance.yaml and reference/reports

## History
- 2026-11-17 b69: created from the OpenTelemetry GenAI agent span conventions
