---
name: Keep an output abbreviation only if tokens fall, not just bytes
kind: technique
attached_to:
  - {to: represent-prompt-data-for-the-model, as: technique}
---
Write tool output with field names once in a table header. Apply a further abbreviation only if the whole render saves at least 64 bytes and 15%, and a tokenizer proxy shows tokens did not rise.

## Sources
- sources/repos/DeusData__codebase-memory-mcp.md: compact_out.c; some shorter renders raised real tokenizer counts

## History
- 2026-11-17 b91: created from the codebase-memory-mcp repository
