---
name: One search over related tasks can share what it learns across them
aliases: [multi-task optimization, cross-task learning]
kind: principle
parent: null
theme: improving-the-harness
hubs:
  - {hub: self-improvement-stalls, role: primary}
relations:
  - {to: search-from-an-archive, type: overlaps, why: "shared: an evolutionary search over candidates; differs: this is about optimizing one candidate across many tasks instead of a separate run per task"}
---
When optimizing a prompt or program for many related tasks, one search over all of them can carry what it learns between tasks; check transfer and regressions, since evidence that it matches dedicated runs is selective.

## Implementations
- sources/repos/gepa-ai__gepa.md: GEPA's multi-task mode optimizes one shared candidate across related KernelBench problems

## History
- 2026-11-17 f-b127: created (verifier b127, missed GEPA item 16): no held idea covers cross-task optimization; its finding multi-task-search-beat-single-task-reruns attached with the selection limit
- 2026-11-27 improving-the-harness closeout: statement revised per improving-the-harness/3 (sources/owner/2026-11-27-walkthrough-improving-the-harness-3-search-and-learning.md; review/improving-the-harness-3-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
