---
name: Tests were disabled mostly to hide failures, and disabled flaky tests seldom returned
kind: finding
attached_to:
  - {to: exceptions-retire-by-check, as: evidence+}
---
Of 338 sampled disabled tests, 40.6% were disabled to hide failures, including 42 flaky tests of which only 7 came back; 23.8% were work-in-progress precautions and 11.6% moved to manual runs.

## Sources
- notes/items/doi-org-10-1145-3468264-3468609.md: RQ3 Table 7; two coders, kappa 0.7

## History
- 2026-11-17 b82: created from the disabled-tests study (ESEC/FSE 2021)
