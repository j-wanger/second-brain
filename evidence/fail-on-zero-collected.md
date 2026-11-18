---
name: Make the test runner fail when it collects zero tests
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Have the test runner fail on "collected 0 items", so an empty or broken selection is never read as a pass.

## Sources
- notes/items/arxiv-org-abs-2510-18270.md: TestPrune's runner
- sources/repos/ucr-riple__NITR.md: evaluator/shared/module/unit_test_module.py records a finding when the runner reports no tests found but at least one was expected

## History
- 2026-11-16 b50: created from TestPrune
- 2026-11-18 b161: Sources line from the NITR repo note
