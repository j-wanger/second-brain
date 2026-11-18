---
name: Store the agent transcript as a git note on the commit it made
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
A hook after each shell call spots a git commit and stores the agent transcript as a git note on it, under its own notes ref. When the parent's note shares the session, only later entries are kept.

## Sources
- sources/repos/re-cinq__shift-log.md: PostToolUse hook on Bash matching "git commit"; notes under refs/notes/shiftlog keep git log clean; the parent note's last entry id bounds each commit's slice (read in code; unmeasured)

## History
- 2026-11-18 b152: created from the shift-log repo study
