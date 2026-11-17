---
name: Keep live state in a database rebuildable from a file archive
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Keep live coordination state in a database, and every message, reservation and profile as files in a git archive, so the database can be rebuilt from the archive.

## Sources
- notes/items/gh-dicklesworthstone-mcp-agent-mail-rust.md: write-behind git commits; am doctor reconstruct rebuilds SQLite from the archive

## History
- 2026-11-17 b84: created from MCP Agent Mail
