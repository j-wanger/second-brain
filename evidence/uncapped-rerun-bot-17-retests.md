---
name: One PR needed 17 retests; a later rerun bot showed no per-PR cap
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
One PR needed 17 retests, as cited in the thread announcing the removal of in-job retries; a later rerun bot posts at most one retest every 20 minutes, with no per-PR cap seen.

## Sources
- notes/items/gh-kubernetes-community-blob-main-contributors-devel-sig-testing-flaky-tests-md.md: the retester bot's config and the announcement thread; the missing cap is inferred from its query and arguments

## History
- 2026-11-16 b46: created from Kubernetes' flaky-test policy
- 2026-11-16 f-b46: statement no longer ties the 17 retests to the bot or states the note's opinion that cheap reruns let flakes pile up (verifier b46, log 6655)
