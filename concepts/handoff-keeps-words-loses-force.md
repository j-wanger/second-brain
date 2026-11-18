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
status: dropped
demoted_to: handoff-keeps-words-loses-force
---
Applied to a blocker passed in a summarized handoff: its words can survive while its force is lost, a stop becoming a caveat or a named duty becoming optional, so the next agent takes the forbidden action.

## Implementations
- notes/items/arxiv-org-abs-2608-24569.md: a reviewer detects a blocker, a generator writes the handoff, an executor sees only the handoff; ownership deferral and multihop compression turned stops into forbidden actions
- sources/repos/razzant__ouroboros.md: prompts/SYSTEM.md; a delegated child gets the whole assignment and the human's words that caused it verbatim, never the whole dialogue (unmeasured)

## History
- 2026-11-16 b42: created from the handoff blocker-erosion paper as a child of share-full-traces-between-agents (adds: the blocker's force, not its words, is what a summary loses)
- 2026-11-16 b52: evidence attached from the Cockroach Labs pipeline post; statement unchanged
- 2026-11-16 b59: overlaps relation to the new compaction-carries-the-next-action (Compact-Bench); statement unchanged
- 2026-11-18 b151: Implementations line from the Ouroboros repo study; statement unchanged
- 2026-11-18 f-b151: verifier b151 (log 20241): blind first positions are about independent first judgments, not a handoff's force; clause dropped from the razzant__ouroboros line; statement unchanged
- 2026-11-18 c: demoted to finding handoff-keeps-words-loses-force on share-full-traces-between-agents: An observed failure ('words can survive while its force is lost') of a summarized handoff, which is the case share-full-traces-between-agents warns against by passing 'the full trace ... not just a task message'.
