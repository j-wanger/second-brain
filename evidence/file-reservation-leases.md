---
name: Reserve files for an agent with expiring, overlap-checked leases
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
  - {to: coordinate-for-agent-death, as: technique}
---
Coordinate agents in one checkout with file reservations held as leases: a glob, a holder and an expiry, checked with a symmetric overlap test, so a crashed agent cannot hold a lock forever.

## Sources
- notes/items/gh-dicklesworthstone-mcp-agent-mail-rust.md: file_reservation_paths and pattern_overlap.rs; read, not run
- sources/repos/Dicklesworthstone__mcp_agent_mail_rust.md: README and reservations.rs; TTL at least 60 seconds, overlaps reported as conflicts, chosen over hard locks so crashed agents' claims expire
- sources/repos/neul-labs__grite.md: lock.rs; TTL leases on repo, path and issue namespaces; advisory, and the default policy only warns on conflict

## History
- 2026-11-17 b84: created from MCP Agent Mail
- 2026-11-17 b92: Sources line from the mcp_agent_mail_rust repo study; also attached to coordinate-for-agent-death
- 2026-11-18 b143: Sources line from the grite repo study
