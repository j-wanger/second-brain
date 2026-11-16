---
name: Count merge conflicts per file by replaying past merges
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
Measure where parallel work collides by replaying past merges with git merge-tree in a scratch clone and counting conflicts per file; re-run the replay after a change to see whether conflicts fell.

## Sources
- notes/items/gh-twisted-towncrier.md: the note author's replay; proposed as the before-and-after measure

## History
- 2026-11-16 b38: created from the towncrier study
