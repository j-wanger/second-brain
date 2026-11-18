---
name: When no attempt passes, return the one closest to expected
kind: technique
attached_to:
  - {to: coverage-then-selection, as: technique}
---
When the attempt budget runs out with no passing attempt, return the attempt whose test output is closest to the expected output (numeric absolute difference, else count of mismatched lines), not the last attempt.

## Sources
- sources/repos/nju-websoft__PairCoder.md: src/gen/driver/test_code_on_cases.py, src/gen/utils.py (unmeasured)

## History
- 2026-11-18 b144: created from the PairCoder repo
