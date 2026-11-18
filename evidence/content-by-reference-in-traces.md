---
name: "Keep message content out of traces, by reference"
kind: technique
attached_to:
  - {to: bound-durable-records, as: technique}
---
Keep message and tool content opt-in in traces, with a reference form that points to external storage, so large prompts and tool results stay out of the trace.

## Sources
- notes/items/opentelemetry-io-docs-specs-semconv-gen-ai-gen-ai-agent-spans.md: the _ref attribute forms; the note would point to transcripts stored outside the agent's sandbox so hidden material cannot leak
- sources/repos/open-telemetry__semantic-conventions-genai.md: docs/gen-ai/gen-ai-spans.md: content off by default, external storage with references recommended in production; one switch (NO_CONTENT default) gates prompts, tool payloads, retrieval queries and memory records, and an invalid value falls back to NO_CONTENT (unmeasured)

## History
- 2026-11-17 b69: created from the OpenTelemetry GenAI agent span conventions
- 2026-11-18 b146: Sources line from the OpenTelemetry GenAI semantic conventions repo study
