---
name: A fix commit without a test fails unless a reason is written
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
A deterministic pull request check fails when a fix commit touches source with no added or changed test, unless the description states a written no-test reason; it refuses if the head moved while checking.

## Sources
- notes/items/gh-sisyphuslabs-dori-superagent.md: verify-pr.ts; unmeasured

## History
- 2026-11-16 b47: created from the dori-superagent study
