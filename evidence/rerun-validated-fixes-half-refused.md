---
name: Developers refused about half of the fixes reruns had validated
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
48% of flaky-test fixes that passed every rerun were refused by developers, for copying a helper's body instead of calling it, weakening the test, dropping assertions, or length.

## Sources
- notes/items/arxiv-org-abs-2511-14002.md: Section IV

## History
- 2026-11-17 b73: created from the FlakyGuard paper; the rerun check passed work its reviewers rejected
