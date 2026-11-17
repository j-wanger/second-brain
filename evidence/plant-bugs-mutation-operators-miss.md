---
name: Plant the bug kinds standard mutation operators miss
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Plant bugs that standard mutation operators cannot produce: a wrong identifier of the same type, a removed return, break or continue, a changed declaration initializer, and spec-level errors.

## Sources
- notes/items/arxiv-org-abs-2103-07189.md: drawn from the paper's sample of uncoupled real bugs (the note's recipe)

## History
- 2026-11-17 b78: created from Google's mutation testing in code review study
