---
name: A removed in-job retry came back on release branches and lingered
kind: finding
attached_to:
  - {to: exceptions-retire-by-check, as: evidence+}
---
After one large project removed automatic in-job test retries in 2019, release branches got the retry back within four days, and leftover retries were still being removed in 2024.

## Sources
- notes/items/gh-kubernetes-community-blob-main-contributors-devel-sig-testing-flaky-tests-md.md: the 2019 announcement and later test-infra PRs

## History
- 2026-11-16 b46: created from Kubernetes' flaky-test policy
