---
name: Remove superseded facts before the agent sees them
aliases: [conflict resolution, selective forgetting]
kind: principle
state: proposed
hubs:
  - {hub: agent-memory, edge: used_for, part: "facts that later facts override", conditions: null, evidence: "PAHF embodied: pre-action-only memory 35.7 after preferences changed vs 44.8 with no memory; post-action correction 68.3; MemoryAgentBench: every method fails multi-hop conflict resolution (best ~28%); 'prefer newest' prompt rule moved single-hop 36 to 40 but multi-hop to 4", cost: "a curation step"}
  - {hub: nana-pi, edge: applies_to, part: "seat briefs and HANDOFF lines contradicted by older memory; curate rather than ask the agent to resolve", conditions: "inferred; plain recall may matter more", evidence: "proposed", cost: "about a day for a probe"}
  - {hub: agent-self-correction, edge: used_for, part: "correcting a stored belief after an action fails", conditions: "needs an after-action correction channel; asking up front stops once notes feel confident", evidence: "PAHF theory: about one error per preference switch with update-on-first-error", cost: "one change-detection step per feedback"}
relations:
  - {to: append-only-memory, type: contrasts, why: "an add-only store keeps stale facts, so they must be filtered at read time"}
  - {to: long-context-degrades, type: supports, why: "conflict failures grow with length"}
---
Agents do not reliably let a newer fact override an older one, and telling them to prefer the newest does not fix it. Stale memory can do worse than none; replace or remove it before exposure.

## Implementations
- notes/items/arxiv-org-abs-2507-05257.md: MemoryAgentBench FactConsolidation; all memory systems fail multi-hop updates
- notes/items/arxiv-org-abs-2602-16173.md: PAHF rewrites the nearest note when feedback changes a preference; without that, confident stale notes did worse than no memory

## History
- 2026-11-15 b1: created from MemoryAgentBench
- 2026-11-15 b2: refined with PAHF; statement now says stale memory can be worse than none and allows replace as well as remove; seat edge moved to nana-pi
