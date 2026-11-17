---
name: Show the model only the failing case of a table test, then graft the fix back
kind: technique
attached_to:
  - {to: give-the-located-target, as: technique}
---
Before the model sees a table-driven test, delete the sibling cases with an AST pass so only the failing case remains, then graft the model's fix back into the full table.

## Sources
- notes/items/arxiv-org-abs-2511-14002.md: Section III-D

## History
- 2026-11-17 b73: created from the FlakyGuard paper
