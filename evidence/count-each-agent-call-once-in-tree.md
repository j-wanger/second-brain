---
name: Count each model and tool call once across the agent tree
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Count per-invocation calls only for an agent's own inference and tool calls: sub-agent and transferred-to agent calls count on their own invocation, a retried operation counts once, and provider-side tools are not counted.

## Sources
- sources/repos/open-telemetry__semantic-conventions-genai.md: docs/gen-ai/gen-ai-metrics.md (unmeasured)

## History
- 2026-11-18 b146: created from the OpenTelemetry GenAI semantic conventions repo study
