---
name: Running a flaky test alone hides its flakiness
kind: finding
attached_to:
  - {to: exceptions-retire-by-check, as: evidence+}
---
Of 107 flaky tests, 57 never flipped when run alone 4,000 times, and per-test process isolation cost 618% more time, so a run-alone list hides flakes rather than fixing them.

## Sources
- notes/items/doi-org-10-1145-3476105.md: a 2021 flaky-test survey, Sec. 4.1.1 and Table 11

## History
- 2026-11-16 b35: created from the flaky-test survey
