---
name: Check memory rules with code, not a model
aliases: [deterministic validators at boundaries]
kind: principle
state: proposed
hubs:
  - {hub: agent-memory, edge: used_for, part: "keeping memory within budget and protected paths", conditions: null, evidence: "letta-code (design, not measured); Mem0 reversal from LLM-judged updates to code dedup (gain unverified)", cost: "low"}
  - {hub: na-na, edge: applies_to, part: "harness rule; nana already caps memory lines", conditions: null, evidence: "source says it fits the owner's posture", cost: "low"}
relations:
  - {to: small-always-loaded-layer, type: supports, why: "enforces the budget"}
  - {to: deterministic-baseline-first, type: overlaps, why: "shared: prefer code over model judgment; differs: this enforces limits at a boundary, that one is the order to try methods in"}
---
Limits on what an agent may store (size budgets, depth, read-only files, well-formed updates, duplicates) are enforced by code at the boundary, not left to the model. A malformed update leaves the old memory in place.

## Implementations
- notes/items/arxiv-org-abs-2310-08560.md: letta-code validates the memory tree for depth, per-file and total char budgets, and read-only globs against a trusted prior tree
- notes/items/arxiv-org-abs-2504-07952.md: Dynamic Cheatsheet keeps the old cheatsheet when curator output fails to parse; its size limit is only a prompt instruction (the gap)
- notes/items/arxiv-org-abs-2504-19413.md: Mem0 dropped LLM-judged UPDATE/DELETE for an MD5-hash dedup in code (reported large gain, unverified)
- notes/items/arxiv-org-abs-2602-16173.md: PAHF gates writes with LLM yes/no checks and merges into the nearest note with no threshold, so any change can rewrite an unrelated note (the case to avoid)

## History
- 2026-11-15 b1: created from MemGPT/letta-code
- 2026-11-15 b1: refined with Dynamic Cheatsheet; added the keep-old-on-bad-update guard, and DC shows a prompt-only cap lets the curator silently drop content
- 2026-11-15 b1: refined with Mem0; added duplicates to what code checks; Mem0's reversal is the first evidence (unverified) rather than design argument
- 2026-11-15 b2: refined with PAHF; statement unchanged; a model-gated, threshold-less merge is a silent corruption path
