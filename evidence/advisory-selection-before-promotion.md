---
name: Run test selection advisory until it has a clean record
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Run coverage-based test selection beside the required full suite and promote it only after a sustained stretch where it never missed a failure the full suite caught. Coverage misses non-code inputs read as data, build config and macros.

## Sources
- notes/items/gh-max-sixty-worktrunk.md: .github/workflows/affected.yaml with continue-on-error; after promotion the full suite moves to nightly

## History
- 2026-11-16 b37: created from worktrunk
