---
name: Per-change fragments would clear appends to a shared table, not row edits
kind: finding
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: evidence+}
---
Of 9 merge conflicts read in a shared requirements table, 6 were two branches appending rows at the tail of one section and 3 had both sides editing the same row; add-only fragments clear the appends, not the edits.

## Sources
- notes/items/gh-twisted-towncrier.md: the note author's reading of conflicted merges in one repository

## History
- 2026-11-16 b38: created from the towncrier study
