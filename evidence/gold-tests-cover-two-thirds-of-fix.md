---
name: Reference tests ran only about two thirds of the fix's changed lines
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
In a reproduction-test benchmark, the human gold tests newly covered 71.84%, 69.12% and 65.13% of the gold fix's executable changed lines on three splits (276, 433 and 2294 instances), so the reference sets no full-coverage ceiling.

## Sources
- sources/repos/logic-star-ai__swt-bench.md: README table, coverage delta of gold tests on Lite, Verified and Full; gold runs only

## History
- 2026-11-18 b139: created from the SWT-Bench repo study
