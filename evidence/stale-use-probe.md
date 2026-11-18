---
name: Plant superseded facts and score whether they are used
kind: technique
attached_to:
  - {to: evaluate-memory-over-time, as: technique}
aliases: [forgetting evidence, must-not-appear criteria, stale-use column]
---
The planted items include facts later changed or deleted; each question lists what must not appear, and use of a stale fact is scored apart from recall.

## Sources
- notes/items/arxiv-org-abs-2604-20006.md: Memora gives each question memory evidence (must appear) and forgetting evidence (deleted or replaced, must not appear), taken from a simulator's memory trace
- notes/items/arxiv-org-abs-2507-05257.md: MemoryAgentBench FactConsolidation plants an old fact and its correction and checks which one is used
- notes/items/gh-hust-ai-hyz-memoryagentbench.md: the repo's substring grader passes an answer listing both old and new values; the note scores correct only when the new value is present and the old one absent
- sources/repos/geniesinc__Memora.md: judge sub-questions are tagged memory_presence or forgetting_absence and combined as FAMA = max(0, MPA - lambda*(1 - FAA)), lambda the share of forgetting sub-questions

## History
- 2026-11-15 b2: created from Memora as a child of planted-ground-truth; MemoryAgentBench's FactConsolidation line moved here from the parent, since it is the same probe
- 2026-11-15 b3: overlap added to retention-over-lifespan (PerMemBench)
- 2026-11-15 b3: bound relation added to obligations-before-prohibitions (always-on survey)
- 2026-11-16 s2: moved from concepts/ to evidence/ as a technique attached to evaluate-memory-over-time (hub review v2, signed off); hub links and concept relations dropped
- 2026-11-17 b81: Sources line from the MemoryAgentBench repo; statement unchanged
- 2026-11-17 b127: Sources line from the Memora repo study; statement unchanged
