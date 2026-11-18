---
name: Generate a search server's instructions from its live index state
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Build a search tool server's instructions from the index's current state, such as document count, collection names and missing embeddings, emitting names only and pointing to a status tool for the details.

## Sources
- sources/repos/tobi__qmd.md: src/mcp/server.ts; per-collection counts and descriptions can run to ~1.5 KB, so they are left to the status tool (unmeasured)

## History
- 2026-11-18 b160: created from the qmd repo study
