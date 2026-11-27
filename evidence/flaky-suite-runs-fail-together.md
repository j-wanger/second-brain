---
name: Several flaky tests in a suite often failed in the same run
kind: finding
attached_to:
  - {to: fix-the-class-at-a-shared-point, as: evidence+}
---
On average 5.4% of suite runs had a flaky failure; in 21% to 57% of suites with several flaky tests, those tests failed together, a co-failure that may point to a shared cause worth investigating, not proof of one.

## Sources
- notes/items/cs-gmu-edu-winglam-publications-2020-lametal20issre-pdf.md: the shared-cause reading is the note's; Java modules only

## History
- 2026-11-16 b43: created from Lam et al., flaky-test reruns (ISSRE 2020)
- 2026-11-27 improving-the-harness closeout: statement revised per improving-the-harness/1 (sources/owner/2026-11-27-walkthrough-improving-the-harness-1-improvement-triggers.md; review/improving-the-harness-1-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
