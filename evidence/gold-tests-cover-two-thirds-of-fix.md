---
name: Reference tests newly covered only about two thirds of the fix's changed lines
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
In a reproduction-test benchmark, the human gold tests newly covered 71.84%, 69.12% and 65.13% of the gold fix's executable changed lines on three splits (276, 433 and 2294 instances), not counting lines the existing suite already ran.

## Sources
- sources/repos/logic-star-ai__swt-bench.md: README table, coverage delta of gold tests on Lite, Verified and Full; gold runs only

## History
- 2026-11-18 b139: created from the SWT-Bench repo study
- 2026-11-18 f-b139: verifier b139 (log 19067): name says 'newly covered' and the ceiling clause is replaced by the metric's limit, since coverage delta counts only lines beyond the existing suite
