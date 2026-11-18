---
name: Reference scenarios show little agent-level telemetry
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
In conformance runs of reference scenarios against mock servers, memory spans came only from aws-bedrock-agentcore and google-adk, plan spans only from crewai and langchain, and per-invocation call metrics only from adk_a2a and google-adk.

## Sources
- sources/repos/open-telemetry__semantic-conventions-genai.md: reference/README.md reports; one small scenario per library against a local mock server, not full library capability; no trial counts or versions stated

## History
- 2026-11-18 b146: created from the OpenTelemetry GenAI semantic conventions repo study
- 2026-11-18 f-b146: renamed to the reference-scenario scope (verifier b146, log 19617): the old name asserted a library-wide claim the source's own limit rules out; the evidence+ attach to check-the-scoring-instrument is left for the owner
