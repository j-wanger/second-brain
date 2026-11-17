---
name: Reserve files for an agent with expiring, overlap-checked leases
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
Coordinate agents in one checkout with file reservations held as leases: a glob, a holder and an expiry, checked with a symmetric overlap test, so a crashed agent cannot hold a lock forever.

## Sources
- notes/items/gh-dicklesworthstone-mcp-agent-mail-rust.md: file_reservation_paths and pattern_overlap.rs; read, not run

## History
- 2026-11-17 b84: created from MCP Agent Mail
