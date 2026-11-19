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
- 2026-11-17 b125: Sources line added from the TestGenEval repo study
- 2026-11-17 f-b125: verifier b125 (log 17351): TestGenEval repo Sources line removed; the TestGenEval note line already cites filter_unittests.py
- 2026-11-19 b169: moved from check-the-scoring-instrument to measure-checker-on-a-panel (consolidation): drops tasks whose reference tests do not exercise the code, guarding against an under-checking checker
- 2026-11-19 f-b169: verifier b169 (log 22709): unclear settled by reading the TestGenEval note (dataset hygiene): the filter checks that benchmark items are valid, not a checker scored on valid and wrong candidates; restored to check-the-scoring-instrument (technique) beside the item-validity sibling benchmark-validity-rubric
