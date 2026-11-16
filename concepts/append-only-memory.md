---
name: Memory only adds; nothing is overwritten
aliases: [append-only store, invalidate don't delete]
kind: pattern
state: proposed
hubs:
  - {hub: agent-memory, edge: used_for, part: "how to write and correct memory", conditions: "needs dedup and retrieval that copes with a growing store", evidence: "Mem0 moved from LLM-picked ADD/UPDATE/DELETE to add-only and reports a large gain (unverified)", cost: "store grows"}
  - {hub: knowledge-wiki, edge: applies_to, part: "append-only episodic log", conditions: null, evidence: "FRAMEWORK section 8", cost: null}
relations:
  - {to: drop-stale-before-exposure, type: contrasts, why: "keeping superseded facts in the store is fine only if they are filtered out before the agent reads them"}
  - {to: capture-now-organize-later, type: supports, why: "cheap capture is append-only; organizing comes later"}
  - {to: deterministic-memory-validator, type: supports, why: "dedup is done by code, not a model"}
---
New facts are added and linked to related old ones; nothing is edited or deleted in place, and a conflicting fact marks the old one invalid. A model choosing what to overwrite is a source of loss.

## Implementations
- notes/items/arxiv-org-abs-2504-19413.md: Mem0 current code extracts add-only memories linked by ID; Mem0g marks clashing graph edges invalid instead of deleting
- bound: notes/items/arxiv-org-abs-2508-06433.md: Memp reflect overwrites a procedure in place after failure and slightly beats add-only policies (+0.7, single run, unchecked)

## History
- 2026-11-15 b1: created from Mem0
- 2026-11-15 b2: bounded with Memp; statement unchanged; one weak counterexample where in-place LLM rewrite did marginally better
