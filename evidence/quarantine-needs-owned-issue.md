---
name: Quarantine a flaky test only with an owned, urgent issue
kind: technique
attached_to:
  - {to: exceptions-retire-by-check, as: technique}
---
A tag drops a flaky test from blocking jobs while a dedicated job still runs it, only with an urgent issue for its owners. It ends in a fix that restores the test, or deletion when other tests cover it.

## Sources
- notes/items/gh-kubernetes-community-blob-main-contributors-devel-sig-testing-flaky-tests-md.md: Kubernetes' [Flaky] tag and kind/flake issue rule (unmeasured)

## History
- 2026-11-16 b46: created from Kubernetes' flaky-test policy
