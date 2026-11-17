---
name: An uncapped rerun bot let one PR need 17 retests
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
A bot that reran failing approved PRs every 20 minutes, with no per-PR cap seen in its query, left one PR needing 17 retests; cheap reruns let flakes pile up instead of being fixed.

## Sources
- notes/items/gh-kubernetes-community-blob-main-contributors-devel-sig-testing-flaky-tests-md.md: the retester bot's config and the announcement thread; the missing cap is inferred from its query and arguments

## History
- 2026-11-16 b46: created from Kubernetes' flaky-test policy
