---
name: Strip timing from test names before matching expected tests
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Before comparing a run's test names with the expected fail-to-pass and pass-to-pass lists, strip timing suffixes from both, since some datasets were captured with durations in the names.

## Sources
- sources/repos/SWE-rebench__SWE-rebench-V2.md: scripts/eval.py (unmeasured)

## History
- 2026-11-17 b104: created from the SWE-rebench V2 repo study
