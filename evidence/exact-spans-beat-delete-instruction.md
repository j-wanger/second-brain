---
name: Exact spans moved deletion success; an explicit instruction did not
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
  - {to: enforce-advice-at-action-points, as: evidence+}
---
On delete-only edits, an explicit 'delete, no guards' instruction moved success by -2.5 to +2.5 points, while giving the exact spans to delete raised every model, by 6.5 to 31.5 points.

## Sources
- notes/items/arxiv-org-abs-2607-28887.md: CanItDelete cue ladder, Table 16; the note author's arithmetic; single-file multi-hunk edits

## History
- 2026-11-16 b33: created from To Add Is Machine, To Delete Is Human
