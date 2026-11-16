---
name: Find files that change together from the commit log
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
From the git log alone, each file pair in a commit gains a shared revision; coupling is shared over mean revisions of both files, x 100. Check against it a hand-kept list of files parallel work must not share.

## Sources
- notes/items/gh-adamtornhill-code-maat.md: Code Maat; defaults drop commits over 30 files and need 5 shared revisions and degree 30; the list check is the note's inference
- notes/items/gh-adamtornhill-code-maat.md: filter source-to-test pairs, which top the raw list when code is committed with its test, and skip time-window grouping, which merges unrelated work at high commit rates

## History
- 2026-11-16 b35: created from the Code Maat repo
