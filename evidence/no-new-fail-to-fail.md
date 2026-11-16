---
name: A test suite fails if it adds any test that fails on the fix
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Count a generated suite as a success only if it adds at least one new fail-to-pass test over the bare baseline and no new pass-to-fail or fail-to-fail test; one test failing everywhere disqualifies the whole submission.

## Sources
- notes/items/arxiv-org-abs-2406-12952.md: SWT-Bench src/grading.py get_resolution_success

## History
- 2026-11-16 b25: created from SWT-Bench
