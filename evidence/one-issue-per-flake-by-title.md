---
name: One issue per flaky test, found by a fixed title
kind: technique
attached_to:
  - {to: fix-the-flaky-head, as: technique}
---
Keep one issue per flaky test: search by test name first, title it with a fixed prefix as a lookup key, paste the whole failing log, link durable artifacts, and record jobs, tests and since when.

## Sources
- notes/items/gh-kubernetes-community-blob-main-contributors-devel-sig-testing-flaky-tests-md.md: Kubernetes' flake issue rules and template (unmeasured)

## History
- 2026-11-16 b46: created from Kubernetes' flaky-test policy
