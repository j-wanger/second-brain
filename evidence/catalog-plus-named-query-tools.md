---
name: Two fixed tools, a catalog and a named query, over any number of queries
kind: technique
attached_to:
  - {to: consolidate-tools-by-task, as: technique}
---
Give agents a read-only evidence server with exactly two tools, a catalog then a named query, so the tool list stays constant however many queries exist; raw SQL and arbitrary query definitions are not accepted.

## Sources
- sources/repos/githubnext__gh-cao.md: docs/agent-analysis.md and activity/mcp-server.mjs; read, not run

## History
- 2026-11-17 b128: created from the Central Agentic Ops repo study
