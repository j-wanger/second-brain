---
name: Compute the next-work list from a dependency graph
kind: technique
attached_to:
  - {to: one-unit-per-fresh-session, as: technique}
---
Give each work item its dependencies and compute what is ready: open items whose dependencies are all closed, sorted by priority, with a separate cycle check. A dependency on a missing item blocks its dependent forever with no warning.

## Sources
- notes/items/gh-wedow-ticket.md: cmd_ready, cmd_blocked and cmd_dep_cycle as single awk passes over one file per ticket; the missing-dependency case is inferred from the code

## History
- 2026-11-17 b74: created from tk (wedow/ticket)
