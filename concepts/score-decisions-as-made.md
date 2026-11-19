---
name: Score an online decision on what it knew then
aliases: [no hindsight labels, "re-run don't simulate"]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: freeze-memory-before-scoring, type: overlaps, why: "shared: information from later must not flatter the score; differs: there the leak enters the agent's context, here it enters the grading of its past decisions"}
---
When a system decides as a stream goes by, grade each decision as it stood at that moment, and measure its effect by re-running with it in place. Labels revised later and outcomes simulated after the fact overstate it.

## Implementations
- notes/items/arxiv-org-abs-2605-25535.md: PerMemBench reads the structure-aware gate's labels only at the end and simulates gated memory by deleting writes from ungated snapshots (the case to avoid)

## History
- 2026-11-15 b3: created from PerMemBench
- 2026-11-16 s2: hub review v2 applied (signed off): hub misleading-scores
- 2026-11-16 b11: hindsight-oracle-suite attached; statement unchanged
- 2026-11-16 b13: evidence-sufficiency-step-marker (technique) attached from ImpasseBench; statement unchanged
- 2026-11-16 b22: hide-later-calls-when-scoring (technique) attached from METR inspect-agents; statement unchanged
- 2026-11-16 b38: replay-with-runs-before-cutoff (technique) attached from siftwise; statement unchanged
