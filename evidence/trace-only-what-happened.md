---
name: "Record a trace field or span only for what happened and can be told apart"
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Emit a trace field or span only for what happened and is distinguishable: a conversation id only if one exists, a plan span only if planning differs from a model call, a model-call span only from the calling library.

## Sources
- notes/items/opentelemetry-io-docs-specs-semconv-gen-ai-gen-ai-agent-spans.md: OpenTelemetry GenAI agent span conventions and reference/AGENTS.md ownership rule; whole spec in Development

## History
- 2026-11-17 b69: created from the OpenTelemetry GenAI agent span conventions
