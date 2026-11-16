---
name: Plant known items to score exactly
aliases: [planted bugs, needle in filler, mutation testing]
kind: pattern
state: proposed
hubs:
  - {hub: agent-evaluation, edge: used_for, part: "building tests with exact ground truth", conditions: "the haystack must exceed what fits in one context to test memory at scale (LongMemEval S fits in 128k); do not label the answer for the agent (e.g. serial numbers marking the newer fact)", evidence: "LongMemEval 500 curated questions; na-na planted bugs and mutants", cost: "curation; LongMemEval kept ~5% of generated items"}
  - {hub: na-na, edge: applies_to, part: "planted bugs and hidden mutants; proposed stale-fact probe in briefs or HANDOFF lines", conditions: null, evidence: "existing harness", cost: null}
relations:
  - {to: separate-retrieval-from-use, type: supports, why: "known locations make recall exact"}
  - {to: shift-ground-truth-and-retest, type: overlaps, why: "shared: known answers make scoring exact; differs: that one changes the answers between phases to measure staleness"}
---
Hide known items with labelled locations inside realistic filler, so both whether they were found and whether the final answer is right can be scored exactly.

## Implementations
- notes/items/arxiv-org-abs-2410-10813.md: LongMemEval hides indirect evidence statements in filler sessions, labelled has_answer and answer_session_ids
- notes/items/arxiv-org-abs-2507-05257.md: MemoryAgentBench FactConsolidation plants an old fact and its correction and checks which one is used
- na-na: planted bugs and hidden mutants in its test-design track

## History
- 2026-11-15 b1: created from LongMemEval
- 2026-11-15 b1: refined with MemoryAgentBench; added the condition that planting must not hint at the answer
- 2026-11-15 b2: relation added to shift-ground-truth-and-retest (partial overlap)
