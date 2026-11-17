---
name: Even 500 reruns rarely reproduce a known flake
kind: finding
attached_to:
  - {to: zero-count-bounds-the-rate, as: evidence+}
---
500 reruns on the same code and machine setup reproduced a failure for only 17% to 43% of known flaky tests.

## Sources
- notes/items/microsoft-com-en-us-research-publication-a-study-on-the-lifecycle-of-flaky-tests.md: Sec. 4.2

## History
- 2026-11-16 b48: created from the Microsoft flaky-test lifecycle study
