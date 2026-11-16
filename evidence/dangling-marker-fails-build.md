---
name: A code marker naming a nonexistent requirement fails the build
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Link code to requirements with comment markers that name requirement IDs, and fail the build when a marker names an ID that does not exist.

## Sources
- notes/items/gh-strictdoc-project-strictdoc.md: @relation markers; validate_and_resolve raises on an unknown UID

## History
- 2026-11-16 b38: created from StrictDoc
