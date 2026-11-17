---
name: Most flaky fixes changed only test code
kind: finding
attached_to:
  - {to: flaky-defect-sits-in-the-test, as: evidence+}
  - {to: wait-on-the-condition-not-time, as: evidence+}
---
At Microsoft, 71% of flaky-test fixes touched only test code, 12% touched source and 5% deleted the test; Async Wait caused 78% of the flakes.

## Sources
- notes/items/microsoft-com-en-us-research-publication-a-study-on-the-lifecycle-of-flaky-tests.md: Sec. 4.5

## History
- 2026-11-16 b48: created from the Microsoft flaky-test lifecycle study
