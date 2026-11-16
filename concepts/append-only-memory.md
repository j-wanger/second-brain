---
name: Memory adds and retires entries; it never rewrites them
aliases: [append-only store, invalidate don't delete, no in-place rewrite]
kind: pattern
parent: null
hubs:
  - {hub: agent-memory, edge: used_for, part: "how to write and correct memory", conditions: "needs dedup and retrieval that copes with a growing store", evidence: "Mem0 moved from LLM-picked ADD/UPDATE/DELETE to add-only and reports a large gain (unverified); memory-collapse ablation: in-place rewrite 43.2, append-only 50.0, add plus delete 64.0, raw 76.6; streamed rewriting took a 100%-solved ARC slice to ~53%", cost: "store grows unless entries are pruned"}
relations:
  - {to: drop-stale-before-exposure, type: contrasts, why: "keeping superseded facts in the store is fine only if they are filtered out before the agent reads them"}
  - {to: capture-now-organize-later, type: supports, why: "cheap capture is append-only; organizing comes later"}
  - {to: deterministic-memory-validator, type: supports, why: "dedup is done by code, not a model"}
---
New facts are added and linked to related old ones; old entries are marked invalid or removed whole, never edited in place. Repeated model rewriting loses value even when fed perfect input.

## Implementations
- notes/items/arxiv-org-abs-2504-19413.md: Mem0 current code extracts add-only memories linked by ID; Mem0g marks clashing graph edges invalid instead of deleting
- bound: notes/items/arxiv-org-abs-2508-06433.md: Memp reflect overwrites a procedure in place after failure and slightly beats add-only policies (+0.7, single run, unchecked)
- notes/items/arxiv-org-abs-2605-06527.md: CUPMem marks items ACTIVE or STALE and archives, never deletes; adds UNKNOWN_CURRENT for an old value that is unsafe with no replacement yet
- notes/items/arxiv-org-abs-2605-12978.md: memory-collapse study: seven frameworks and five backbones rise then fall under repeated LLM consolidation; one-shot consolidation stays at ceiling, so the damage is the rewriting
- notes/items/arxiv-org-abs-2605-27141.md: VitaBench 2.0 rewrite backend merges the whole profile in one LLM call per step and trails full context (0.454 vs 0.503), though it beats RAG

## History
- 2026-11-15 b1: created from Mem0
- 2026-11-15 b2: bounded with Memp; statement unchanged; one weak counterexample where in-place LLM rewrite did marginally better
- 2026-11-15 b2: refined with STALE; statement unchanged; a status-based store with a third state, unknown
- 2026-11-15 b2: corrected with the memory-collapse study; "nothing deleted" dropped because pruning whole entries helped (add plus delete beat append-only); the core is no in-place rewrite, now with controlled evidence; the Memp bound stays as the one weak counterexample
- 2026-11-15 s1: project content moved to consumption layer
- 2026-11-15 b3: refined with VitaBench 2.0; statement unchanged; whole-profile rewriting loses to raw history
