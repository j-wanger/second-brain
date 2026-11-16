---
name: "Dedupe generated assertions by text, syntax tree and renamed syntax tree"
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Before scoring generated assertions, remove duplicates three ways: by exact text, by syntax tree, and by syntax tree with variables renamed, so restated copies do not count twice.

## Sources
- notes/items/gh-microsoft-intent-formalization.md: FSE'24 response_preprocessing.py duplicateChecker

## History
- 2026-11-16 b28: created, from intent-formalization
