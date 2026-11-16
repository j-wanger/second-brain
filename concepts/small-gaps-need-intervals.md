---
name: Report run-to-run spread before ranking
aliases: [confidence intervals, repeated runs, noise floor]
kind: principle
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: no-weighted-composite-score, type: supports, why: "per-class scores shrink each sample, so spread matters more"}
---
Run repeats or compute intervals and report the spread with each score. On a few hundred items, gaps of a few points are often noise, and a ranking without spread cannot tell.

## Implementations
- notes/items/arxiv-org-abs-2605-20926.md: MemConflict ranks systems on about 200 static queries from 12 synthetic users with no confidence intervals (the case to avoid)
- notes/items/arxiv-org-abs-2605-14678.md: pi-Bench runs each model three times and reports standard deviations, mostly under 2 points
- notes/items/arxiv-org-abs-2607-10608.md: Compliance Trap pairs every memory run with a same-seed no-memory run and reports sign-flip permutation tests and paired bootstrap CIs
- notes/items/arxiv-org-abs-2607-27080.md: MemSecBench runs each case-configuration once and calls its backend rates descriptive (the honest version of the gap)
- notes/items/arxiv-org-abs-2411-00640.md: Adding Error Bars to Evals treats questions as a sample and gives standard errors, clustered and paired forms, and sample-size planning
- notes/items/arxiv-org-abs-2610-34577.md: Rethinking Verification compares 17 designs on 31-task and reduced subsets with no visible intervals, while one design's gain ranged from -1.2 to +19.0 across models (the case to avoid)
- notes/items/danluu-com-agentic-testing.md: Dan Luu runs about 80 runs per cell and shows 50% bootstrap intervals beside cost
- notes/items/arxiv-org-abs-2505-22954.md: Darwin Godel Machine compares single-run accuracies with a fixed 0.1 noise leeway and no significance test (the case to avoid)

## History
- 2026-11-15 b3: created from MemConflict, with pi-Bench as the positive case
- 2026-11-15 b3: refined with the Compliance Trap; statement unchanged; pairing on task and seed as the way to get tight intervals
- 2026-11-15 b3: refined with MemSecBench; statement unchanged
- 2026-11-16 s2: hub review v2 applied (signed off): hub misleading-scores
- 2026-11-16 b4: refined with Adding Error Bars to Evals; statement unchanged; clustered-standard-errors, paired-difference-comparison and power-before-running attached
- 2026-11-16 b4: refined with Rethinking Verification in Agent Harnesses; statement unchanged; per-model spread as large as the mean effect
- 2026-11-16 b4: refined with Dan Luu's agentic testing post; statement unchanged
- 2026-11-16 b6: refined with Darwin Godel Machine; statement unchanged
