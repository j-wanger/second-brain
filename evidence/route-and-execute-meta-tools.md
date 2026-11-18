---
name: Two meta-tools stand in for a large tool pool
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Expose only two tools: route, which takes a query naming the server and tool wanted and returns the top matching tools with their input schemas, and execute, which calls a tool route returned.

## Sources
- sources/repos/icip-cas__LiveMCPBench.md: MCP Copilot baseline over a large pool of live MCP servers; the query carries server and tool descriptions in a tag

## History
- 2026-11-17 b132: created from the LiveMCPBench repository
