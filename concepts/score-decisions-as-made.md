---
name: Score an online decision on what it knew then
aliases: ["no future knowledge attributed", "label simulated outcomes"]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: "freeze-memory-before-scoring", type: "overlaps", why: "shared: later information must not be passed off as available to the agent; differs: there it leaks into the agent's context, here into grading its past decisions, where later outcome evidence can still establish what happened"}
---
When a system decides as a stream goes by, grade each decision on the information available then, apart from the outcome learned later. Later evidence must not pass as known then; label simulated outcomes with their assumptions.

## Implementations
- notes/items/arxiv-org-abs-2605-25535.md: PerMemBench reads the structure-aware gate's labels only at the end and simulates gated memory by deleting writes from ungated snapshots (the case to avoid)

## History
- 2026-11-15 b3: created from PerMemBench
- 2026-11-16 s2: hub review v2 applied (signed off): hub misleading-scores
- 2026-11-16 b11: hindsight-oracle-suite attached; statement unchanged
- 2026-11-16 b13: evidence-sufficiency-step-marker (technique) attached from ImpasseBench; statement unchanged
- 2026-11-16 b22: hide-later-calls-when-scoring (technique) attached from METR inspect-agents; statement unchanged
- 2026-11-16 b38: replay-with-runs-before-cutoff (technique) attached from siftwise; statement unchanged
- 2026-11-27 evaluation closeout: aliases revised per evaluation/3 (sources/owner/2026-11-27-walkthrough-evaluation-3-measurement-and-reporting.md; review/evaluation-3-metadata-2026-11-27.json); relation why (to freeze-memory-before-scoring) revised per evaluation/3 (sources/owner/2026-11-27-walkthrough-evaluation-3-measurement-and-reporting.md; review/evaluation-3-metadata-2026-11-27.json); Atlas recording at the evaluation theme closeout.
- 2026-11-27 p: owner accepted proposal score-decisions-as-made@evaluation-walkthrough-2026-11-27; statement replaced
