---
name: Report run-to-run spread before ranking
aliases: [confidence intervals, repeated runs, noise floor]
kind: principle
parent: null
hubs:
  - {hub: agent-evaluation, edge: used_for, part: "deciding whether a difference between systems is real", conditions: "small or synthetic test sets, single runs", evidence: "MemConflict ranks six systems to two decimals on ~200 static queries with no intervals; pi-Bench reports 3 runs with SD mostly under 2 points", cost: "repeated runs or a bootstrap"}
relations:
  - {to: no-weighted-composite-score, type: supports, why: "per-class scores shrink each sample, so spread matters more"}
---
Run repeats or compute intervals and report the spread with each score. On a few hundred items, gaps of a few points are often noise, and a ranking without spread cannot tell.

## Implementations
- notes/items/arxiv-org-abs-2605-20926.md: MemConflict ranks systems on about 200 static queries from 12 synthetic users with no confidence intervals (the case to avoid)
- notes/items/arxiv-org-abs-2605-14678.md: pi-Bench runs each model three times and reports standard deviations, mostly under 2 points
- notes/items/arxiv-org-abs-2607-10608.md: Compliance Trap pairs every memory run with a same-seed no-memory run and reports sign-flip permutation tests and paired bootstrap CIs
- notes/items/arxiv-org-abs-2607-27080.md: MemSecBench runs each case-configuration once and calls its backend rates descriptive (the honest version of the gap)

## History
- 2026-11-15 b3: created from MemConflict, with pi-Bench as the positive case
- 2026-11-15 b3: refined with the Compliance Trap; statement unchanged; pairing on task and seed as the way to get tight intervals
- 2026-11-15 b3: refined with MemSecBench; statement unchanged
