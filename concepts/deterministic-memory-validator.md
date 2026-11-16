---
name: Check memory rules with code, not a model
aliases: [deterministic validators at boundaries]
kind: principle
parent: deterministic-baseline-first
hubs:
  - {hub: agent-security, edge: used_for, part: "guarding writes to the agent's own files", conditions: "a prompt guard cannot separate good from bad writes", evidence: "OpenClaw file-protection result", cost: "low"}
  - {hub: agent-memory, edge: used_for, part: "keeping memory within budget and protected paths", conditions: null, evidence: "letta-code (design, not measured); Mem0 reversal from LLM-judged updates to code dedup (gain unverified)", cost: "low"}
relations:
  - {to: write-provenance-gate, type: overlaps, why: "shared: a code check at the write boundary; differs: that one checks the source of the content and also acts at retrieval"}
  - {to: small-always-loaded-layer, type: supports, why: "enforces the budget"}
---
Applied to memory writes: code at the boundary enforces size budgets, depth, read-only files, well-formed updates and duplicates. A malformed update leaves the old memory in place.

## Implementations
- notes/items/arxiv-org-abs-2310-08560.md: letta-code validates the memory tree for depth, per-file and total char budgets, and read-only globs against a trusted prior tree
- notes/items/arxiv-org-abs-2504-07952.md: Dynamic Cheatsheet keeps the old cheatsheet when curator output fails to parse; its size limit is only a prompt instruction (the gap)
- notes/items/arxiv-org-abs-2504-19413.md: Mem0 dropped LLM-judged UPDATE/DELETE for an MD5-hash dedup in code (reported large gain, unverified)
- notes/items/arxiv-org-abs-2602-16173.md: PAHF gates writes with LLM yes/no checks and merges into the nearest note with no threshold, so any change can rewrite an unrelated note (the case to avoid)
- notes/items/arxiv-org-abs-2604-04759.md: OpenClaw: a prompt approval rule cut harmful self-writes 87% to 5% and legitimate ones to 0.5-13%

## History
- 2026-11-15 b1: created from MemGPT/letta-code
- 2026-11-15 b1: refined with Dynamic Cheatsheet; added the keep-old-on-bad-update guard, and DC shows a prompt-only cap lets the curator silently drop content
- 2026-11-15 b1: refined with Mem0; added duplicates to what code checks; Mem0's reversal is the first evidence (unverified) rather than design argument
- 2026-11-15 b2: refined with PAHF; statement unchanged; a model-gated, threshold-less merge is a silent corruption path
- 2026-11-15 b2: OpenClaw: a prompt-level guard blocks good and bad writes alike
- 2026-11-15 s1: overlaps with deterministic-baseline-first turned into parent; statement cut to what it adds; project content moved to consumption layer
- 2026-11-15 b3: overlap added to write-provenance-gate (MPBench)
