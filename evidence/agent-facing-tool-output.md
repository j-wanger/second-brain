---
name: Shape a tool's output and docs for an agent reader
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
A tool built for agents caps its output per issue type, serves its docs rewritten for a reader with no context, and gives a short fixed loop with a stop rule: run, fix the hints, repeat until none remain.

## Sources
- notes/items/gh-webpro-nl-knip.md: knip's MCP server caps output at 50 issues per type and 50 unused files; read, not run

## History
- 2026-11-16 b15: created from knip
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): tool output and docs designed for an agent reader
