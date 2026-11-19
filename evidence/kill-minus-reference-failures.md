---
name: "Count a kill only from failures the reference does not share"
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Count a mutant killed only if some test fails on it that does not also fail on the reference program, so flaky or wrong assertions do not count as kills.

## Sources
- notes/items/arxiv-org-abs-2602-08146.md: Sec 3.4, Algorithm 1, Fail(T, m) minus Fail(T, P)

## History
- 2026-11-16 b55: created, from the AdverTest paper note
- 2026-11-19 b169: moved from check-the-scoring-instrument to measure-checker-on-a-panel (consolidation): counts a kill on a wrong candidate only if the test passes the reference, scoring tests on both valid and wrong programs
