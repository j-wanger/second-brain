---
name: "Test the memory stages a claim relies on"
aliases: []
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: ground-truth-unknown, role: primary}
relations: []
---
Test the memory lifecycle stages relevant to the claim, such as adding, retrieving, updating and retiring knowledge, including existing records and changed facts. A single case, such as one new fact carried across sessions, shows only that case.

## Implementations
- notes/items/arxiv-org-abs-2507-05257.md: MemoryAgentBench FactConsolidation plants an old fact and its correction and checks which one is used
- notes/items/arxiv-org-abs-2602-16173.md: PAHF swaps each persona for an evolved version between learning phases
- notes/items/arxiv-org-abs-2603-23231.md: PERMA asks each task at three checkpoints (zero-memory control, right after the relevant sessions, at the end) and at 10% to 100% of history length
- notes/items/arxiv-org-abs-2604-20006.md: Memora gives each question memory evidence (must appear) and forgetting evidence (deleted or replaced, must not appear), taken from a simulator's memory trace
- notes/items/arxiv-org-abs-2605-25535.md: PerMemBench Memory Retention Rate samples 20 checkpoints per fact; presence is judged by an LLM over the top-10 similar entries
- bound: notes/items/gh-hust-ai-hyz-memoryagentbench.md: a probe whose prompt states the resolution rule (larger serial number wins) measures rule following in one prompt, not whether an agent notices a revision unaided (the note's critique, unmeasured)
- sources/repos/DylanZSZ__Memory-Collapse-Eval.md: each memory is rebuilt from the first N trajectories at several checkpoints and scored on one identical eval set beside no-memory and raw-trajectory arms

## History
- 2026-11-16 s2: created in hub review v2 (signed off); sources taken from its attached evidence
- 2026-11-16 b30: library-as-time-series-eval (technique) attached from the skill-library lifecycle survey; statement unchanged
- 2026-11-17 b81: refined with the MemoryAgentBench repo (one line, one bound); statement unchanged
- 2026-11-17 f-b81: MemoryAgentBench harness line removed (verifier b81, log 12402): it asks every question after all chunks are fed, a single end-of-stream snapshot; statement unchanged
- 2026-11-17 b92: refined with the Memory-Collapse-Eval repo study; statement unchanged
- 2026-11-17 b127: memory-reasoning-near-floor (evidence+) attached from the Memora repo study; statement unchanged
- 2026-11-27 p: owner accepted proposal evaluate-memory-over-time@evaluation-walkthrough-2026-11-27; statement replaced
- 2026-11-27 evaluation closeout: display name revised per evaluation/3 (sources/owner/2026-11-27-walkthrough-evaluation-3-measurement-and-reporting.md; review/evaluation-3-idea-rewordings-2026-11-27.md) after the accepted rewording was pulled.
