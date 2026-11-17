---
name: A sticky flaky-test gate grew large and needed repeated fixes
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence-}
---
Making flaky-test alerts sticky produced a 1,005-line detector with 657 lines of tests and about 250 lines of CI config, and five fix rounds followed the change within a month.

## Sources
- notes/items/camunda-github-io-camunda-flaky-test-gate.md: the action folder; filters, a package-match fix, a storage move and a regex anchor

## History
- 2026-11-16 b65: created from Camunda's flaky test gate
