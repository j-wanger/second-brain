---
name: Plant superseded facts and score whether they are used
aliases: [forgetting evidence, must-not-appear criteria, stale-use column]
kind: pattern
parent: planted-ground-truth
hubs:
  - {hub: agent-evaluation, edge: used_for, part: "measuring harm from stale memory, not only recall", conditions: "report stale use as its own count or a gate; folded into a weighted score it can be diluted", evidence: "Memora: the penalty cuts scores 10-43 points and changes rankings; 64% of sampled recommending errors were stale memory", cost: "a must-not-appear check per probe"}
relations:
  - {to: obligations-before-prohibitions, type: bounds, why: "a must-not-appear score alone rewards recalling nothing; pair it with recall"}
  - {to: retention-over-lifespan, type: overlaps, why: "shared: each planted fact has a lifespan; differs: that one checks presence during it, this one checks absence of use after it"}
  - {to: shift-ground-truth-and-retest, type: overlaps, why: "shared: both measure stale memory; differs: that one changes the truth between phases, this one plants old and new facts in one history"}
  - {to: drop-stale-before-exposure, type: supports, why: "measures whether stale facts were kept out"}
  - {to: no-weighted-composite-score, type: supports, why: "stale use needs its own column"}
---
The planted items include facts later changed or deleted; each question lists what must not appear, and use of a stale fact is scored apart from recall.

## Implementations
- notes/items/arxiv-org-abs-2604-20006.md: Memora gives each question memory evidence (must appear) and forgetting evidence (deleted or replaced, must not appear), taken from a simulator's memory trace
- notes/items/arxiv-org-abs-2507-05257.md: MemoryAgentBench FactConsolidation plants an old fact and its correction and checks which one is used

## History
- 2026-11-15 b2: created from Memora as a child of planted-ground-truth; MemoryAgentBench's FactConsolidation line moved here from the parent, since it is the same probe
- 2026-11-15 b3: overlap added to retention-over-lifespan (PerMemBench)
- 2026-11-15 b3: bound relation added to obligations-before-prohibitions (always-on survey)
