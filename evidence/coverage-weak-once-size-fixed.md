---
name: Coverage tracks fault detection weakly once suite size is fixed
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
On 31,000 random suites from five Java projects, size alone predicted mutant kills (r 0.51 to 0.98); with size fixed, the coverage correlation fell to low or moderate, near zero for Joda Time, while Apache POI kept 0.46 to 0.85.

## Sources
- notes/items/doi-org-10-1145-2568225-2568271.md: Inozemtseva and Holmes, ICSE 2014, Section 4; developer unit tests, PIT mutants as the effectiveness measure
- notes/items/doi-org-10-1145-2568225-2568271.md: statement, decision and modified condition coverage correlated with each other at tau 0.91 to 0.92, so the stronger criteria added no information

## History
- 2026-11-16 b11: created from Coverage Is Not Strongly Correlated with Test Suite Effectiveness
