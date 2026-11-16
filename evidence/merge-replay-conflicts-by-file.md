---
name: Most merge conflicts in a parallel-lane repository sat in generated files and ledgers
kind: finding
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: evidence+}
---
Replaying 118 merges of one repository, 67 conflicted: 29 only in two generated files (a code map and a requirements tree), 19 only in shared ledgers, and 19 in other files.

## Sources
- notes/items/gh-twisted-towncrier.md: the note author's git merge-tree replay of a parallel-lane repository

## History
- 2026-11-16 b38: created from the towncrier study
