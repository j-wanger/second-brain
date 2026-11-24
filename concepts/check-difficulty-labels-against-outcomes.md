---
name: Author difficulty labels are a rough guide; check them against measured outcomes
aliases: [author difficulty labels, label calibration against results]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: human-time-is-a-chosen-difficulty-scale, type: overlaps, why: "shared: a difficulty scale is a choice that may not match how hard a task is for agents; differs: that one covers human completion time, this one labels task authors assign"}
  - {to: understanding-not-editing-limits-agents, type: overlaps, why: "shared: a size or length reading of difficulty can mislead; differs: this one checks any author label against measured agent outcomes"}
---
Task difficulty labels that authors assign only roughly track how hard tasks are for agents. Check each label tier against measured outcomes, such as success, turns and cost, before reporting results by it.

## Implementations
- sources/repos/PointFiveLabs__ai-efficiency-benchmark.md: source of the finding very-hard-label-miscalibrated; no separate instance
- notes/items/arxiv-org-abs-2601-11868.md: source of the finding author-difficulty-moderate; no separate instance

## History
- 2026-11-24 b182: created from the PointFive cost benchmark (one label tier miscalibrated) with the Terminal-Bench 2.0 finding author-difficulty-moderate as the second independent source; human-time-is-a-chosen-difficulty-scale covers human time only
