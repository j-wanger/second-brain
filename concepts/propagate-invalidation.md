---
name: A change can make dependent facts stale too
aliases: [indirect invalidation, implicit conflict Type II, unknown-current status]
kind: pattern
parent: drop-stale-before-exposure
hubs:
  - {hub: agent-memory, edge: used_for, part: "finding facts made stale by a change elsewhere", conditions: "needs a map of what depends on what; LLM-built maps add cost and fit the benchmark's own domains", evidence: "STALE: dependent-attribute conflicts harder than same-attribute ones for every model; CUPMem 8.7% to 68.0% overall (GPT-4o-mini)", cost: "a dependency step per write"}
relations: []
---
A change to one fact can invalidate others that depend on it (an injury changes the commute). Record what each item depends on; when it changes, mark dependents stale, or unknown if no replacement is known.

## Implementations
- notes/items/arxiv-org-abs-2605-06527.md: CUPMem asks which neighbouring domains a change affects, then a judge sets INDIRECT_INVALIDATE, WEAK_CHALLENGE or UNKNOWN_CURRENT; stale items are archived

## History
- 2026-11-15 b2: created from STALE as a child of drop-stale-before-exposure
