---
name: Exact spans moved deletion success; an explicit instruction did not
kind: finding
attached_to:
  - {to: give-the-located-target, as: evidence+}
---
On delete-only edits, an explicit 'delete, no guards' instruction moved success by -2.5 to +2.5 points, while giving the exact spans to delete raised every model, by 6.5 to 31.5 points.

## Sources
- notes/items/arxiv-org-abs-2607-28887.md: CanItDelete cue ladder, Table 16; the note author's arithmetic; single-file multi-hunk edits

## History
- 2026-11-16 b33: created from To Add Is Machine, To Delete Is Human
- 2026-11-16 f-b33: moved from feedback-names-the-failure and enforce-advice-at-action-points to the new idea give-the-located-target (verifier b33, log 4400): the spans are task input given before any attempt, and the paper reads the gain as missing location information
