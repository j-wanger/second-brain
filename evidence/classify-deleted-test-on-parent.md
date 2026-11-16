---
name: Classify a removed test by running it on the commit before
kind: technique
attached_to:
  - {to: propagate-invalidation, as: technique}
---
Classify a deleted test as obsolete if a production method it calls was deleted or it no longer compiles on the parent commit, failed if it fails there, and redundant if it passes.

## Sources
- notes/items/2025-msrconf-org-details-msr-2025-technical-papers-24-understanding-test-deletio.md: Section III-D
- notes/items/doi-org-10-1145-2393596-2393634.md: run old tests on new code and new tests on old code; each run's outcome (pass, compile failure, runtime exception, assertion failure) sorts every test change into eight groups

## History
- 2026-11-16 b11: created from Understanding Test Deletion
- 2026-11-16 b35: Sources line added from the test-suite evolution study
