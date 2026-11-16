---
name: Treat a zero file ID as unknown, never a match
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
When comparing files by identity, return no match if either file ID is 0, and leave the text comparison in charge, since some volumes report 0 for every file.

## Sources
- notes/items/gh-pytest-dev-pytest-issues-11895.md: pytest PR 14865 after WinFsp and sshfs-win mounts

## History
- 2026-11-16 b38: created from pytest issue 11895 and its follow-ups
