---
name: Batch judgments only when they need the same evidence
aliases: [criterion clustering, judging batch size]
kind: tradeoff
parent: null
theme: verification
hubs:
  - {hub: wasted-model-calls, role: primary}
  - {hub: unchecked-verdicts, role: also}
relations:
  - {to: generation-unit-size-matters, type: overlaps, why: "shared: how much one model call takes on moves the result; differs: this one is judging criteria batched by shared evidence, that one generation"}
---
When a model judges many criteria, put several in one judging call only if they need the same evidence: that shares the inspection cost, while batching an arbitrary set dilutes attention and lowers accuracy.

## Implementations
- sources/repos/rsanayei__Sauron.md: a model planner groups criteria into clusters that want the same evidence, capped at 12, and each cluster is judged in one session

## History
- 2026-11-18 b153: created from the Sauron repo study; no idea covered how many judgments to batch per call
