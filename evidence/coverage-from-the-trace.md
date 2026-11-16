---
name: "Count what a reviewer read from its tool trace, not its own list"
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Count a hunk as reviewed only if it was in the brief, delivered in a correction round, or covered by successful read calls in the reviewer's event stream, never from its own list; a missing stage exits incomplete.

## Sources
- notes/items/gh-openqodex-openqodex.md: completion check in one pre-push reviewer; read, not run

## History
- 2026-11-16 b14: created from OpenQodex
