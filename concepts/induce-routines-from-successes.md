---
name: Distill reusable lessons from successful runs
aliases: [workflow induction, skill extraction, curated cheatsheet, test-time learning]
kind: process
io: {input: "logged runs graded successful", operation: "dedupe and abstract into short routines, verified tools or edge cases; rewrite the file each time", output: "small lessons file given to the agent on later tasks"}
state: proposed
hubs:
  - {hub: agent-self-correction, edge: used_for, part: "reusing what worked across tasks", conditions: "reliable success label; tasks share a reusable trick; strong model writing it (small models fill it with flawed strategies; Memp: GPT-4o-written procedures lifted a 14B model ~5 points); agents may over-follow a lesson that does not fit; mixing offline and online lessons hurt", evidence: "AWM WebArena 35.5% vs 23.5% (cross-paper); DC Game of 24 10% to 99%, AIME 23 to 50 (30 items, one run); DC hurt MMLU-Pro Engineering 53 to 44; Memp ALFWorld 42.1 to 77.9 but TravelPlanner hard-constraint pass fell (GPT-4o 12.9 to 5.5-9.8)", cost: "one curation call per update"}
  - {hub: agent-memory, edge: used_for, part: "what to store from past runs", conditions: "curated beats raw: appending full history fell below baseline in DC", evidence: "AWM, DC", cost: null}
  - {hub: na-na, edge: applies_to, part: "gene: test-design cheatsheet curated from graded training runs, frozen, at start vs on request; track B: stored verified helper", conditions: "train split only, capped by code", evidence: "proposed", cost: "one call per generation"}
relations:
  - {to: capture-now-organize-later, type: overlaps, why: "shared: a later pass over logged runs produces notes; differs: this keeps only successes and outputs reusable procedures"}
  - {to: abstract-over-concrete-memory, type: supports, why: "abstraction is what makes lessons transfer"}
  - {to: freeze-memory-before-scoring, type: supports, why: "learned lessons must not be learned on scored items"}
---
From runs that succeeded, extract a small set of reusable lessons (step routines with placeholders, or a verified tool) and give them to the agent on later tasks. Curated lessons help; raw past history does not.

## Implementations
- notes/items/arxiv-org-abs-2409-07429.md: AWM induces per-site workflow files from judged-successful trajectories, by LM prompt or by rule-based dedupe
- notes/items/arxiv-org-abs-2504-07952.md: Dynamic Cheatsheet curator rewrites a cheatsheet of strategies, snippets and edge cases after each query
- notes/items/arxiv-org-abs-2508-06433.md: Memp builds procedures (scripts, trajectories or both) from past runs, retrieved by task similarity; GPT-4o-built memory lifted Qwen2.5-14B

## History
- 2026-11-15 b1: created from AWM, partial overlap with capture-now-organize-later
- 2026-11-15 b1: refined with Dynamic Cheatsheet; widened from routines to lessons incl. verified tools, added that curated beats raw history (DC full-history arm fell below baseline)
- 2026-11-15 b2: refined with Memp; statement unchanged; conditions now say the writer model matters more than the user model (strong-written lessons help a weak one), plus a regression case
