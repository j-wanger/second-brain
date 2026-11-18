---
name: Drop benchmark items whose reference tests do not cover the target code
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
When building a test-generation benchmark, drop examples whose gold human tests do not cover the code under test, so the reference suite the score compares against actually exercises it.

## Sources
- notes/items/gh-facebookresearch-testgeneval.md: creation/filter_unittests.py
- sources/repos/facebookresearch__testgeneval.md: filter_unittests.py drops a datapoint whose gold tests give no coverage in any setting; kept datapoints store baseline coverage, so generated tests score as improvement over it

## History
- 2026-11-16 b27: created from the TestGenEval repo
- 2026-11-17 b125: Sources line added from the TestGenEval repo study
