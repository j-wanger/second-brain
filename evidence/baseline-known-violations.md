---
name: Freeze today's violations in a baseline and fail only on new ones
kind: technique
attached_to:
  - {to: exceptions-retire-by-check, as: technique}
---
When adding a check to code that already breaks it, write the current violations to a baseline file, lower their severity, and fail only on violations not in the baseline; report known against current.

## Sources
- notes/items/gh-sverweij-dependency-cruiser.md: depcruise-baseline and soften-known-violations.mjs; the baseline has no stated exit per entry

## History
- 2026-11-16 b53: created from dependency-cruiser
