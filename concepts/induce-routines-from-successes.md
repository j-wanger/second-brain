---
name: Distill reusable lessons from successful runs
aliases: [workflow induction, skill extraction, curated cheatsheet, test-time learning]
kind: process
parent: capture-now-organize-later
io: {input: "logged runs graded successful", operation: "dedupe and abstract into short routines, verified tools or edge cases; rewrite the file each time", output: "small lessons file given to the agent on later tasks"}
hubs:
  - {hub: agent-self-correction, edge: used_for, part: "reusing what worked across tasks", conditions: "reliable success label; tasks share a reusable trick; strong model writing it (small models fill it with flawed strategies; Memp: GPT-4o-written procedures lifted a 14B model ~5 points); agents may over-follow a lesson that does not fit; mixing offline and online lessons hurt", evidence: "AWM WebArena 35.5% vs 23.5% (cross-paper); DC Game of 24 10% to 99%, AIME 23 to 50 (30 items, one run); DC hurt MMLU-Pro Engineering 53 to 44; Memp ALFWorld 42.1 to 77.9 but TravelPlanner hard-constraint pass fell (GPT-4o 12.9 to 5.5-9.8)", cost: "one curation call per update"}
  - {hub: agent-memory, edge: used_for, part: "what to store from past runs", conditions: "curated beat raw in DC (full history fell below baseline); raw episodes matched or beat ACE, AWM and DC in most rows of the memory-collapse study; consolidate once per task family, not after every batch", evidence: "AWM, DC; memory collapse: AWM on WebShop 0.64 at 8 examples to 0.20 at 128", cost: null}
relations:
  - {to: abstract-over-concrete-memory, type: supports, why: "abstraction is what makes lessons transfer"}
  - {to: freeze-memory-before-scoring, type: supports, why: "learned lessons must not be learned on scored items"}
---
Organize successful runs into a few reusable lessons (routines with placeholders, or a verified tool) for later tasks. Test them against the raw runs they came from; raw sometimes wins.

## Implementations
- notes/items/arxiv-org-abs-2409-07429.md: AWM induces per-site workflow files from judged-successful trajectories, by LM prompt or by rule-based dedupe
- notes/items/arxiv-org-abs-2504-07952.md: Dynamic Cheatsheet curator rewrites a cheatsheet of strategies, snippets and edge cases after each query
- notes/items/arxiv-org-abs-2508-06433.md: Memp builds procedures (scripts, trajectories or both) from past runs, retrieved by task similarity; GPT-4o-built memory lifted Qwen2.5-14B
- bound: notes/items/arxiv-org-abs-2604-14004.md: Memory Transfer Learning distills failed runs too (labelled FAIL); gains held, failure insights not isolated
- bound: notes/items/arxiv-org-abs-2605-12978.md: memory collapse: lessons from perfect input decayed under streamed updates; mixed families sped it
- bound: notes/items/arxiv-org-abs-2606-04329.md: MPBench: experience-to-procedure is a write channel; a planted step in a trace becomes a reusable skill with no validation
- bound: notes/items/arxiv-org-abs-2608-08311.md: Ouroboros pattern register turns recurring failures into error class, root cause and structural fix; its CL-Bench result shows stale lessons and wrong-domain retrieval

## History
- 2026-11-15 b1: created from AWM, partial overlap with capture-now-organize-later
- 2026-11-15 b1: refined with Dynamic Cheatsheet; widened from routines to lessons incl. verified tools, added that curated beats raw history (DC full-history arm fell below baseline)
- 2026-11-15 b2: refined with Memp; statement unchanged; the writer model matters more than the user model
- 2026-11-15 b2: bounded with Memory Transfer Learning ("only successes" may be too strict); corrected with memory collapse: "raw history does not help" was too strong, now "test against raw"
- 2026-11-15 s1: overlaps with capture-now-organize-later turned into parent; statement cut to what it adds; project content moved to consumption layer
- 2026-11-15 b3: bounded with MPBench; statement unchanged; skill creation needs the same write checks as memory
- 2026-11-15 b3: bounded with Ouroboros; statement unchanged; lessons from failures again, and lessons going stale
