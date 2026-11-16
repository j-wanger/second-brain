---
name: One stressed rerun exposed most known flakes
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
Rerunning under CPU and memory stress made 26 of 40 known flaky tests fail in a single run.

## Sources
- notes/items/doi-org-10-1145-3476105.md: a 2021 flaky-test survey, Sec. 5.1, on the Shaker tool

## History
- 2026-11-16 b35: created from the flaky-test survey
