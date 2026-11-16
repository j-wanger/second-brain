---
name: Fail a declared dependency the code no longer uses
kind: technique
attached_to:
  - {to: exceptions-retire-by-check, as: technique}
---
Check a dependency declaration in both directions: fail on an undeclared import, and, in exact mode, re-check with each declared edge removed and fail on any declared edge the code no longer uses.

## Sources
- notes/items/gh-tach-org-tach.md: detect_unused_dependencies in src/commands/sync.rs

## History
- 2026-11-16 b38: created from tach
