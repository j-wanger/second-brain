---
name: Carry trace context inside each MCP message, not the transport
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Propagate trace context for MCP tool calls inside each request's params._meta, and have the receiver take its parent from there, since one MCP request can be served by several HTTP requests, such as retries.

## Sources
- sources/repos/open-telemetry__semantic-conventions-genai.md: docs/gen-ai/mcp.md (unmeasured)

## History
- 2026-11-18 f-b146: created from the OpenTelemetry GenAI semantic conventions repo study, extraction item 7, which got no outcome in b146 (verifier b146, missed)
