---
name: Plan a benchmark's refresh and retirement when building it
aliases: [benchmark lifecycle, benchmark saturation]
kind: process
parent: null
theme: evaluation
io: {input: a fixed benchmark in use, operation: "date its items, write refresh and retirement criteria at design time, and check them as models are scored", output: "a refreshed release or a retired benchmark"}
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: judge-eval-by-signal-to-noise, type: overlaps, why: "shared: a saturated set no longer separates systems; differs: that one judges an eval at one moment, this one plans for the loss of separation as the set ages"}
  - {to: benchmark-contamination, type: overlaps, why: "shared: items reaching training data inflate scores; differs: that one probes for memorised answers, this one sets when a set is refreshed or retired"}
---
A fixed benchmark wears out with age: its top systems converge within its noise and its items leak into training data. Write refresh and retirement criteria when building it, date its items, and refresh or retire it when they trigger.

## Implementations
- notes/items/arxiv-org-abs-2602-16763.md: a saturation study of public benchmarks recommends rotating hidden subsets or refreshing pools, and retirement criteria written at design time (unmeasured)

## History
- 2026-11-19 b168: created by the promotion pass (theme gap: benchmark lifecycle) from findings and techniques already in the store
