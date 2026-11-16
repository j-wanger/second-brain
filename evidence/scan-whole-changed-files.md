---
name: A range scan reads each changed file whole
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
In a range scan, read each changed file's whole blob at each commit rather than only the added lines, diff merges against their first parent, and scan from the merge-base to the tip with no all-refs flag.

## Sources
- notes/items/gh-gitleaks-gitleaks-issues-2218.md: the note's own range scanner, read with its tests; a 10-commit range took 3.1 s against 4.3 s for a whole-tree scan

## History
- 2026-11-16 b36: created from gitleaks #2218
