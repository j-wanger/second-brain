---
name: Gate a score as a ratchet against the base, not a threshold
kind: technique
attached_to:
  - {to: passing-code-still-erodes, as: technique}
---
Gate each commit as a ratchet against the base: fail when any file's score drops below its base score, rather than when it falls under a fixed threshold.

## Sources
- notes/items/codescene-com-blog-case-study-refactoring-at-scale-with-agents.md: hooks/pre-commit and src/delta.rs compute_verdict

## History
- 2026-11-16 b34: created from the CodeScene refactoring case
