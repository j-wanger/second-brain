---
name: Store one direction of a relation and derive the reverse on read
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Store a relation in one direction only, such as an item's dependencies, and compute the reverse links (what it blocks) when the item is shown, so two stored copies cannot drift apart.

## Sources
- notes/items/gh-wedow-ticket.md: cmd_show appends computed Blockers, Blocking and children sections that are not stored in the file

## History
- 2026-11-17 b74: created from tk (wedow/ticket)
