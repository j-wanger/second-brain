---
name: Diff runs per case and fail when a question disappears
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Compare two runs keyed on case and operator, separate fixed from no longer tested and removed, and fail on any disappearance, since a score can rise because the question shrank.

## Sources
- notes/items/gh-egnaro9-evalmut.md: evalmut/diff.py
- sources/repos/egnaro9__evalmut.md: evalmut/diff.py; a hole that vanished because its operator stopped applying is reported as no longer tested, never as fixed

## History
- 2026-11-16 b27: created from evalmut
- 2026-11-17 b122: Sources line from the evalmut repo note
