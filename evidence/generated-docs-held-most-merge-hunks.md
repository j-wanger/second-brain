---
name: Generated docs, not the source table, held most merge conflict hunks
kind: finding
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: evidence+}
---
Replaying 514 merges of parallel lanes in one repository, two committed generated files had 453 and 264 conflict hunks against 38 in their source table; splitting the table into one file per row would remove only 17 of the 38.

## Sources
- notes/items/gh-doorstop-dev-doorstop.md: the note author's git merge-file replay; approximate, criss-cross merges may differ, crude hunk classifier

## History
- 2026-11-16 b36: created from the Doorstop note
