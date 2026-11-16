---
name: Remove superseded facts before the agent sees them
aliases: [conflict resolution, selective forgetting]
kind: principle
parent: memory-fit-for-use
hubs:
  - {hub: agent-memory, edge: used_for, part: "facts that later facts override", conditions: null, evidence: "PAHF embodied: pre-action-only memory 35.7 after preferences changed vs 44.8 with no memory; post-action correction 68.3; MemoryAgentBench: every method fails multi-hop conflict resolution (best ~28%); 'prefer newest' prompt rule moved single-hop 36 to 40 but multi-hop to 4; Memora: memory agents' stale-use penalty grows from weekly to quarterly histories (18.2 to 29.5) while plain LLMs' shrinks as old facts leave the window; STALE: implied changes, best model 55.2%, memory frameworks mostly under 10%", cost: "a curation step"}
  - {hub: agent-self-correction, edge: used_for, part: "correcting a stored belief after an action fails", conditions: "needs an after-action correction channel; asking up front stops once notes feel confident", evidence: "PAHF theory: about one error per preference switch with update-on-first-error", cost: "one change-detection step per feedback"}
relations:
  - {to: append-only-memory, type: contrasts, why: "an add-only store keeps stale facts, so they must be filtered at read time"}
  - {to: long-context-degrades, type: supports, why: "conflict failures grow with length"}
---
Agents do not reliably let a newer fact override an older one, even with both in view, and least when the change is only implied. Stale memory can do worse than none; retire it before exposure.

## Implementations
- notes/items/arxiv-org-abs-2507-05257.md: MemoryAgentBench FactConsolidation; all memory systems fail multi-hop updates
- notes/items/arxiv-org-abs-2602-16173.md: PAHF rewrites the nearest note when feedback changes a preference; without that, confident stale notes did worse than no memory
- notes/items/arxiv-org-abs-2604-20006.md: Memora: memory that keeps old facts without retiring them hurts more as the store grows; 64% of recommending errors were stale memory
- notes/items/arxiv-org-abs-2605-06527.md: STALE: old entry in the top 3 when new evidence arrives 60.5% of the time, yet 3.3% marked for update; CUPMem adjudicating on write lifts GPT-4o-mini 8.7% to 68.0%
- child: propagate-invalidation (a change also stales facts that depend on it)

## History
- 2026-11-15 b1: created from MemoryAgentBench
- 2026-11-15 b2: refined with PAHF; statement now says stale memory can be worse than none and allows replace as well as remove
- 2026-11-15 b2: refined with Memora; statement unchanged; harm from unretired facts grows with store age
- 2026-11-15 b2: refined with STALE; statement now says the failure holds with both facts in view and is worst for implied changes; the prompt-rule clause moved to evidence; propagate-invalidation placed as child
- 2026-11-15 s1: project content moved to consumption layer
- 2026-11-15 b3: placed under new parent memory-fit-for-use (MemConflict); this concept is its dynamic case, where the newer fact is the valid one; statement unchanged
