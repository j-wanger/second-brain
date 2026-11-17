---
name: Classify a failure by rerunning on a commit where it passed
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Rerun a failing test on a commit where it passed before; a flip across several hosts means flaky. Rerun suspected environment failures, such as date or month-end, on the latest commit where all tests passed.

## Sources
- notes/items/dropbox-tech-tech-2019-05-athena-our-automated-build-health-management-system.md: Athena's flake detection; up to ten retries chosen after experimentation

## History
- 2026-11-16 b44: created from Dropbox's Athena post; the cause is classified from rerun evidence before acting
