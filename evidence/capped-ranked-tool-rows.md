---
name: Agent-facing tools cap rows by default, strongest first
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Bound an agent tool's response by default: return at most 10 files per language and 50 coupling rows, ranked strongest first, with -1 as an explicit request for everything.

## Sources
- sources/repos/boyter__scc.md: scc MCP server tool parameters in mcp.go; unmeasured

## History
- 2026-11-17 b117: created from the scc repo study
