---
name: A tool result lists what it could not check and why
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
When part of a check needs a large resource the tool will not fetch itself, such as a 548 MB model, the result lists that part under unavailable with the reason, so the assistant can ask the user before downloading.

## Sources
- sources/repos/kucherenko__jscpd.md: mcp/tools.rs and docs/ai-ready.md; the server never downloads the model (unmeasured)

## History
- 2026-11-18 b136: created from the jscpd repo study
