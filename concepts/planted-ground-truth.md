---
name: Plant known items to score exactly
aliases: [planted bugs, needle in filler, mutation testing]
kind: pattern
parent: null
hubs:
  - {hub: agent-evaluation, edge: used_for, part: "building tests with exact ground truth", conditions: "the haystack must exceed what fits in one context to test memory at scale (LongMemEval S fits in 128k); do not label the answer for the agent (e.g. serial numbers marking the newer fact); one planted sentence tests only lookup, so spread the evidence over sessions when combining is the skill under test; give planted items IDs and match them exactly rather than having a model judge which item was found", evidence: "LongMemEval 500 curated questions", cost: "curation; LongMemEval kept ~5% of generated items"}
relations:
  - {to: separate-retrieval-from-use, type: supports, why: "known locations make recall exact"}
  - {to: shift-ground-truth-and-retest, type: overlaps, why: "shared: known answers make scoring exact; differs: that one changes the answers between phases to measure staleness"}
---
Hide known items with labelled locations inside realistic filler, so both whether they were found and whether the final answer is right can be scored exactly.

## Implementations
- notes/items/arxiv-org-abs-2410-10813.md: LongMemEval hides indirect evidence statements in filler sessions, labelled has_answer and answer_session_ids
- child: stale-use-probe (the planted items include superseded facts that must not appear)
- notes/items/arxiv-org-abs-2604-20006.md: Memora builds ground truth from a simulator that writes the full memory state before and after each session, not from labelling
- notes/items/arxiv-org-abs-2603-23231.md: PERMA plants preferences as first statements and later refinements across sessions and domains, so a task needs several pieces combined
- child: hidden-requirement-status (the planted items are requirements left out of the request)
- notes/items/arxiv-org-abs-2605-20926.md: MemConflict plants conflicts at chosen distances with distractors inside the span, but an LLM judges the gold memory's rank instead of matching an ID (the case to avoid)
- child: retention-over-lifespan (each planted fact has a span in which it must stay stored)

## History
- 2026-11-15 b1: created from LongMemEval
- 2026-11-15 b1: refined with MemoryAgentBench; added the condition that planting must not hint at the answer
- 2026-11-15 b2: relation added to shift-ground-truth-and-retest (partial overlap)
- 2026-11-15 b2: refined with PERMA; statement unchanged; condition added: a single planted needle measures retrieval only
- 2026-11-15 b2: refined with Memora (ground truth by construction from a simulator trace); stale-use-probe placed as child and the FactConsolidation line moved to it
- 2026-11-15 s1: project content moved to consumption layer
- 2026-11-15 b3: hidden-requirement-status placed as child (pi-Bench)
- 2026-11-15 b3: refined with MemConflict; statement unchanged; condition added: match planted items by ID, not by model judgment
- 2026-11-15 b3: retention-over-lifespan placed as child (PerMemBench)
