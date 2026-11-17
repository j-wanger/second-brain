---
name: Async-wait flakes were mostly fixed with condition waits
kind: finding
attached_to:
  - {to: time-bound-measures-the-platform, as: evidence+}
  - {to: wait-on-the-condition-not-time, as: evidence+}
---
For async-wait flaky tests, 57% to 86% of fixes added a wait on a condition; only 27% changed a sleep, and 60% of those just lengthened it. For order-dependent tests, 74% of fixes repaired setup or teardown.

## Sources
- notes/items/doi-org-10-1145-3476105.md: a 2021 flaky-test survey, Sec. 6.2.1, Table 12

## History
- 2026-11-16 b35: created from the flaky-test survey
- 2026-11-16 f-fix-b39: also attached to wait-on-the-condition-not-time as evidence+ (verifier fix-b39, log 6033): the survey's Table 12 repairs support condition waits
