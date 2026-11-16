---
name: Split outcomes so tests-pass-but-structure-fails shows on its own
kind: technique
attached_to:
  - {to: passing-code-still-erodes, as: technique}
---
Pass only when functional tests and a structural oracle both pass, and report outcomes as pass, functional fail, structure-only fail, both fail and build error, so the structure-only rate is visible.

## Sources
- notes/items/arxiv-org-abs-2603-27745.md: NITR section 3.3

## History
- 2026-11-16 b26: created from NITR
