---
name: Automatic reruns mostly re-confirmed real failures
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
In one 30-developer project, automatic single reruns were 0.63% of test executions, about $3 a month; 0.54 points of that re-confirmed real failures and only 0.09 points caught flakes.

## Sources
- notes/items/mediatum-ub-tum-de-doc-1730194-1730194-pdf.md: TU Munich and CQSE case study, Sec. IV; UI tests only, one rerun

## History
- 2026-11-16 b39: created from the flaky-test cost case study
