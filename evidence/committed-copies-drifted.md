---
name: Two committed copies of one script drifted
kind: finding
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: evidence+}
---
Two committed copies of one hook script drifted apart, and a bug fix landed in the copy that was not installed, so the installed copy kept the bug. A derived copy kept beside its origin, unchecked, diverges.

## Sources
- notes/items/gh-blader-taskmaster.md: verified by diff in one repo; the note calls it a small case

## History
- 2026-11-16 b14: created from Taskmaster
