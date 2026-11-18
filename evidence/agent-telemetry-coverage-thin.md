---
name: Agent-level telemetry is thin across instrumented libraries
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
In conformance runs of reference scenarios against mock servers, memory spans came only from aws-bedrock-agentcore and google-adk, plan spans only from crewai and langchain, and per-invocation call metrics only from adk_a2a and google-adk.

## Sources
- sources/repos/open-telemetry__semantic-conventions-genai.md: reference/README.md reports; one small scenario per library against a local mock server, not full library capability; no trial counts or versions stated

## History
- 2026-11-18 b146: created from the OpenTelemetry GenAI semantic conventions repo study
