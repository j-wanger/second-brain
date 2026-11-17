---
name: A swallowed glob compile error silently disabled every reservation
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
In a commit guard for file reservations, a glob compile error was swallowed as "no match", which silently disabled every reservation: the guard failed open.

## Sources
- notes/items/gh-dicklesworthstone-mcp-agent-mail-rust.md: a code comment recording a past bug in the guard crate

## History
- 2026-11-17 b84: created from MCP Agent Mail
