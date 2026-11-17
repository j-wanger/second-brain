---
name: A range scan reads each changed file whole
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
In a range scan, read each changed file's whole blob at each commit rather than only the added lines, diff merges against their first parent, and scan from the merge-base to the tip with no all-refs flag.

## Sources
- notes/items/gh-gitleaks-gitleaks-issues-2218.md: the note's own range scanner, read with its tests; a 10-commit range took 3.1 s against 4.3 s for a whole-tree scan
- notes/items/gh-trufflesecurity-trufflehog.md: keeps whole-blob reads over added lines only, which also catch a leak an earlier land let through (inferred)

## History
- 2026-11-16 b36: created from gitleaks #2218
- 2026-11-16 f-b47: Sources line from TruffleHog (verifier b47, log 7029: logged but never written)
