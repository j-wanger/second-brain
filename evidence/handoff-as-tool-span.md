---
name: "Record an agent handoff as a tool span with an agent child"
kind: technique
attached_to:
  - {to: count-feedback-rounds, as: technique}
---
Record a handoff to another agent as a tool-call span with a child agent-invocation span, so feedback rounds and the token cost of each round can be counted directly.

## Sources
- notes/items/opentelemetry-io-docs-specs-semconv-gen-ai-gen-ai-agent-spans.md: the agent-as-a-tool refinement of execute_tool; the counting use is the note's
- sources/repos/open-telemetry__semantic-conventions-genai.md: docs/gen-ai/gen-ai-agent-spans.md: a tool call that transfers work to another agent uses one refinement span with no extra spans; remote and in-process agent invocation and skill loading get their own span types (unmeasured)

## History
- 2026-11-17 b69: created from the OpenTelemetry GenAI agent span conventions
- 2026-11-18 b146: Sources line from the OpenTelemetry GenAI semantic conventions repo study
