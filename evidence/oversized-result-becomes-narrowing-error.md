---
name: Replace an oversized tool result with an error saying how to narrow
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
When a serialized tool result exceeds a byte bound (1 MiB by default), return a small in-band error instead that names how to narrow the call: filters, offset and limit, or compact detail.

## Sources
- sources/repos/MykytaStel__repopilot.md: RepoPilot's MCP server; every result also carries the workspace revision (unmeasured)
- sources/repos/fallow-rs__fallow.md: code mode refuses a snippet result over max_output_bytes whole with ok false, the byte count, a 256-byte preview and 'return a smaller projection', never truncated into invalid JSON

## History
- 2026-11-17 f-b99: created (verifier b99, log 14406): moved from an Implementations line on tool-output-states-its-limits, beside bounded-tools-with-narrowing-note and overflow-read-becomes-retry-notice
- 2026-11-17 b125: Sources line added from the fallow repo study
