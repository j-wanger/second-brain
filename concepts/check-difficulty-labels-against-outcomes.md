---
name: "Author difficulty labels are a starting point to check against agent outcomes"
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
Author difficulty labels can help select tasks but may not match how hard tasks are for agents. State what a label means and check it against relevant agent outcomes before relying on it as agent difficulty.

## Implementations
- sources/repos/PointFiveLabs__ai-efficiency-benchmark.md: source of the finding very-hard-label-miscalibrated; no separate instance
- notes/items/arxiv-org-abs-2601-11868.md: source of the finding author-difficulty-moderate; no separate instance

## History
- 2026-11-24 b182: created from the PointFive cost benchmark (one label tier miscalibrated) with the Terminal-Bench 2.0 finding author-difficulty-moderate as the second independent source; human-time-is-a-chosen-difficulty-scale covers human time only
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/2 (sources/owner/2026-11-26-walkthrough-evaluation-2-task-difficulty.md; review/evaluation-2-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
