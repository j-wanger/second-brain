---
name: "Record an agent handoff as a tool span with an agent child"
kind: technique
attached_to:
  - {to: count-feedback-rounds, as: technique}
---
Record a handoff to another agent as a tool-call span with a child agent-invocation span, so feedback rounds and the token cost of each round can be counted directly.

## Sources
- notes/items/opentelemetry-io-docs-specs-semconv-gen-ai-gen-ai-agent-spans.md: the agent-as-a-tool refinement of execute_tool; the counting use is the note's

## History
- 2026-11-17 b69: created from the OpenTelemetry GenAI agent span conventions
