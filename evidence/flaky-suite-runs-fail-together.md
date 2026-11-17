---
name: Several flaky tests in a suite often failed in the same run
kind: finding
attached_to:
  - {to: fix-the-class-at-a-shared-point, as: evidence+}
---
On average 5.4% of suite runs had a flaky failure; in 21% to 57% of suites with several flaky tests, those tests failed together, suggesting a shared cause one fix could cover.

## Sources
- notes/items/cs-gmu-edu-winglam-publications-2020-lametal20issre-pdf.md: the shared-cause reading is the note's; Java modules only

## History
- 2026-11-16 b43: created from Lam et al., flaky-test reruns (ISSRE 2020)
