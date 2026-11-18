---
name: Test-deselecting flags apply only to the regression suite
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Pass repository-specific flags that deselect tests only to the full regression run, never to the targeted run of the hidden test, so no flag can deselect the test that proves a bug.

## Sources
- sources/repos/facebookresearch__swe-sweep.md: pytest_evaluation.py, suite_args reach run_all only, never run_selected (unmeasured)

## History
- 2026-11-17 b125: created from the SWE-sweep repo study
