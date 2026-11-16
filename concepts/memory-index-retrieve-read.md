---
name: Memory is index, retrieve, read
aliases: [memory design control points]
kind: process
parent: null
io: {input: "history", operation: "form/index (value granularity, key), evolve (consolidate, update, forget), retrieve (timing, query, strategy), read (reading strategy), govern (validate, audit, roll back)", output: "answer"}
hubs:
  - {hub: agent-memory, edge: used_for, part: "comparing memory designs on one map", conditions: null, evidence: "LongMemEval maps nine systems onto it (Table 2); the 2025 memory survey uses formation, evolution, retrieval; always-on survey: of 435 works, 269 study retrieve but 88 audit, 66 forget, 27 rollback, none recovery after corruption", cost: null}
relations:
  - {to: raw-value-summary-key, type: supports, why: "value and key are two of its control points"}
  - {to: note-per-item-before-answer, type: supports, why: "reading strategy is one of its control points"}
---
Any memory system splits into a few operations: form (what unit, what key), evolve (consolidate, update, forget), retrieve (what query, when), read, and govern (validate, audit, roll back). Placing designs on these makes them comparable.

## Implementations
- notes/items/arxiv-org-abs-2410-10813.md: LongMemEval framework places nine memory systems on these four control points
- notes/items/arxiv-org-abs-2512-13564.md: memory survey formalizes formation, evolution (consolidate, update, forget) and retrieval operators over a token-level store
- notes/items/arxiv-org-abs-2605-27141.md: VitaBench 2.0 memory interface is two calls, update() between tasks and read(query) injected at task start, so backends swap under one switch
- notes/items/arxiv-org-abs-2606-30306.md: always-on agents survey adds validate, audit and rollback to the lifecycle and six per-item axes (authority, scope, mutability, provenance, recoverability, actionability)

## History
- 2026-11-15 b1: created from LongMemEval
- 2026-11-15 b2: refined with the memory survey; widened to add an evolve step (update and forget), which LongMemEval's map leaves out; aliases kept
- 2026-11-15 b3: refined with VitaBench 2.0; statement unchanged; a minimal two-call interface (evolve, read) for comparing backends
- 2026-11-15 b3: refined with the always-on agents survey; widened with a govern step (validate, audit, roll back), the least-studied part
