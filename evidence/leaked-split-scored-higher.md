---
name: The split keeping possibly leaked functions scored higher
kind: finding
attached_to:
  - {to: benchmark-contamination, as: evidence+}
---
Averaged over 12 open models generating unit tests, the split keeping possibly leaked functions scored 47.07% Pass@1 and 40.07% branch coverage, against 41.32% and 30.22% on the decontaminated split; both splits hold only functions of cyclomatic complexity 10 or more.

## Sources
- sources/repos/huangd1999__UnLeakedTestBench.md: README table, UnLeakedTestBench (3,909 functions) against PreLeakedTestBench (18,169); leakage flagged by search, models up to 33B, no intervals; the paper's own tables give 12.69% Pass@1 on the decontaminated split (decontaminated-complex-functions-scored-far-lower), disagreeing with this README

## History
- 2026-11-17 b131: created from the UnLeakedTestBench repo study
- 2026-11-18 f-b131: statement no longer says the splits are equally complex, only that both pass the complexity threshold; Sources line notes the paper's 12.69% disagreeing with the README (verifier b131, log 18117)
