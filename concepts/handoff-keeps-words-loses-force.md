---
name: A summarized handoff can keep a blocker's words but lose its force
aliases: [blocker erosion, caveat drift, handoff deactivation]
kind: principle
parent: share-full-traces-between-agents
hubs:
  - {hub: missing-information, role: primary}
  - {hub: agent-oversteps-its-limits, role: also}
relations:
  - {to: compaction-carries-the-next-action, type: overlaps, why: "shared: a summary keeps the content while losing what drives the next step; differs: that one is working progress within one run, this one a blocker's force across agents"}
  - {to: persist-state-before-context-loss, type: overlaps, why: "shared: a rewrite of context drops what later steps must keep; differs: that one is about compaction in one agent, this one about a blocker's force across agents"}
  - {to: enforce-advice-at-action-points, type: supports, why: "a check at the moment of action contained what the eroded handoff let through"}
---
Applied to a blocker passed in a summarized handoff: its words can survive while its force is lost, a stop becoming a caveat or a named duty becoming optional, so the next agent takes the forbidden action.

## Implementations
- notes/items/arxiv-org-abs-2608-24569.md: a reviewer detects a blocker, a generator writes the handoff, an executor sees only the handoff; ownership deferral and multihop compression turned stops into forbidden actions
- sources/repos/razzant__ouroboros.md: prompts/SYSTEM.md; a delegated child gets the whole assignment and the human's words that caused it verbatim, never the whole dialogue; first positions are formed blind before reading others (unmeasured)

## History
- 2026-11-16 b42: created from the handoff blocker-erosion paper as a child of share-full-traces-between-agents (adds: the blocker's force, not its words, is what a summary loses)
- 2026-11-16 b52: evidence attached from the Cockroach Labs pipeline post; statement unchanged
- 2026-11-16 b59: overlaps relation to the new compaction-carries-the-next-action (Compact-Bench); statement unchanged
- 2026-11-18 b151: Implementations line from the Ouroboros repo study; statement unchanged
