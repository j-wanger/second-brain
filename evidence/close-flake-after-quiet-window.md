---
name: Never close an unreproduced flake; close after a quiet window
kind: technique
attached_to:
  - {to: exceptions-retire-by-check, as: technique}
---
Keep a flake issue open after a fix and never close one that was not reproduced; add logging so each recurrence narrows the cause, and close only after three months with no recurrence.

## Sources
- notes/items/gh-kubernetes-community-blob-main-contributors-devel-sig-testing-flaky-tests-md.md: Kubernetes' owner rules for flake issues (unmeasured)

## History
- 2026-11-16 b46: created from Kubernetes' flaky-test policy
