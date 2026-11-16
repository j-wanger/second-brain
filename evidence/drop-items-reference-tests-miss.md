---
name: Drop benchmark items whose reference tests do not cover the target code
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
When building a test-generation benchmark, drop examples whose gold human tests do not cover the code under test, so the reference suite the score compares against actually exercises it.

## Sources
- notes/items/gh-facebookresearch-testgeneval.md: creation/filter_unittests.py

## History
- 2026-11-16 b27: created from the TestGenEval repo
