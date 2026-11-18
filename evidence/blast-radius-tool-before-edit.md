---
name: A co-change tool tells the agent what else to read before editing
kind: technique
attached_to:
  - {to: give-the-located-target, as: technique}
---
Give the agent a tool returning a file's blast radius from git history: each file that changes with it and P(it changes given the target changed), to call before editing to find what else to read or change.

## Sources
- sources/repos/boyter__scc.md: scc MCP coupling tool description in mcp.go; unmeasured

## History
- 2026-11-17 b117: created from the scc repo study
