---
name: Grade a removal edit as incomplete or as complete but invalid
kind: technique
attached_to:
  - {to: selective-repair, as: technique}
---
Grade removal edits deterministically: anchor each target by hunk and AST, count a target commented out or wrapped in a dead branch as not deleted, and split failures into incomplete deletion and complete but invalid (over-deletion, out-of-scope).

## Sources
- notes/items/arxiv-org-abs-2607-28887.md: CanItDelete evaluator, Appendix D

## History
- 2026-11-16 b33: created from To Add Is Machine, To Delete Is Human
