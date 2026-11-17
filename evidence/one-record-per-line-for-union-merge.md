---
name: One record per line keeps a line-union merge parseable
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
When records shared through version control are merged by sorting and uniting lines, store one JSON object per line, so the merge only reorders whole records. Fetch into a tracking ref and merge, never straight into the live ref.

## Sources
- notes/items/gh-re-cinq-shift-log.md: shiftlog fetches into a tracking ref, then git notes merge with cat_sort_uniq; indented JSON breaking is inferred from git docs, not run

## History
- 2026-11-16 b47: created from the shift-log study
