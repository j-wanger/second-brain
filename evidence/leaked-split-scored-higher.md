---
name: The split keeping possibly leaked functions scored higher
kind: finding
attached_to:
  - {to: benchmark-contamination, as: evidence+}
---
Averaged over 12 open models generating unit tests, the split keeping possibly leaked functions scored 47.07% Pass@1 and 40.07% branch coverage, against 41.32% and 30.22% on the decontaminated split of equally complex functions.

## Sources
- sources/repos/huangd1999__UnLeakedTestBench.md: README table, UnLeakedTestBench (3,909 functions) against PreLeakedTestBench (18,169); leakage flagged by search, models up to 33B, no intervals

## History
- 2026-11-17 b131: created from the UnLeakedTestBench repo study
