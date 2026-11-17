---
name: File reservations slowed past their budget at sixty agents
kind: finding
attached_to:
  - {to: cap-parallel-agents-at-the-constraint, as: evidence+}
---
A shared file-reservation service missed its 5 s p99 budget in a 60-agent swarm, at about 15 s p99.

## Sources
- notes/items/gh-dicklesworthstone-mcp-agent-mail-rust.md: the project's own limits section, self-reported

## History
- 2026-11-17 b84: created from MCP Agent Mail
