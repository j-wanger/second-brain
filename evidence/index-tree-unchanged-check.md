---
name: Check a child left the git index untouched by comparing tree ids
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Record the git index tree id (write-tree) before a child agent runs and compare it after; a changed id, or any staged file, shows the child touched state it should not have.

## Sources
- notes/items/gh-nicobailon-pi-subagents.md: host-side structural check in one pi extension; read, not run

## History
- 2026-11-16 b14: created from pi-subagents
