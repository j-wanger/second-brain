---
name: Each check declares its trigger paths or is marked always-run
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Each check declares the file patterns that trigger it, or is marked always-run; a check that reads repo-wide data otherwise skips silently, as "no files to check", whenever no matching path changed.

## Sources
- notes/items/gh-pre-commit-pre-commit.md: pre-commit's files, exclude and always_run options; the silent skip is the note's reading

## History
- 2026-11-16 b46: created from pre-commit
