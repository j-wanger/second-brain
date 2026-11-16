---
name: Memory is index, retrieve, read
aliases: [memory design control points]
kind: process
io: {input: "history", operation: "form/index (value granularity, key), evolve (consolidate, update, forget), retrieve (timing, query, strategy), read (reading strategy)", output: "answer"}
state: proposed
hubs:
  - {hub: agent-memory, edge: used_for, part: "comparing memory designs on one map", conditions: null, evidence: "LongMemEval maps nine systems onto it (Table 2); the 2025 memory survey uses formation, evolution, retrieval", cost: null}
relations:
  - {to: raw-value-summary-key, type: supports, why: "value and key are two of its control points"}
  - {to: note-per-item-before-answer, type: supports, why: "reading strategy is one of its control points"}
---
Any memory system splits into a few operations: form (what unit, what key), evolve (consolidate, update, forget), retrieve (what query, when) and read. Placing designs on these makes them comparable.

## Implementations
- notes/items/arxiv-org-abs-2410-10813.md: LongMemEval framework places nine memory systems on these four control points
- notes/items/arxiv-org-abs-2512-13564.md: memory survey formalizes formation, evolution (consolidate, update, forget) and retrieval operators over a token-level store

## History
- 2026-11-15 b1: created from LongMemEval
- 2026-11-15 b2: refined with the memory survey; widened to add an evolve step (update and forget), which LongMemEval's map leaves out; aliases kept
