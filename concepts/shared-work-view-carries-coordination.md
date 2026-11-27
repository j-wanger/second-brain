---
name: A current view of each other's work helps coordinate writers
aliases: [shared work view, code sharing over messaging]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: work-split-across-agents, role: primary}
relations:
  - {to: single-writer-agents, type: overlaps, why: "shared: parallel writers on one task fail to integrate; differs: that one makes responsibility for each change explicit, this one says a current view of each other's work helps when several write; timely messages may also suffice"}
  - {to: share-full-traces-between-agents, type: overlaps, why: "shared: agents on one task need each other's relevant work; differs: that one carries what a receiving role needs in sequence, this one gives parallel writers a current view of each other's work"}
  - {to: shared-roster-lets-agents-pick-roles, type: overlaps, why: "shared: a record every agent reads carries the coordination; differs: this one is a view of each other's actual work, that one visible responsibilities from which agents pick roles"}
---
When several agents write parts of one change, a usable current view of each other's work, such as a task list, shared artifacts or a git remote, can carry the coordination; timely messages may also suffice.

## Implementations
- sources/repos/cooperbench__CooperBench.md: the team harness builds five coordination mechanisms as toggles; the authors read the ablation as code-sharing being the load-bearing mechanism (one model, one seed)
- sources/repos/githubnext__gh-cao.md: a coordination spec targets agents coordinating through committed state, invoked only when changed evidence needs judgment and passing references, since repeated discovery and agent-to-agent messages approach O(CR) and O(A^2) (specification target, unmeasured)
- sources/repos/qybaihe__mu.md: site/content/docs/en/hive.md; agents publish to a shared append-only board, a judge delivers each note to the agents it matters to, marked as a finding, not an instruction, and an unsettled contradiction sends a verifier (unmeasured)
- sources/repos/rm206__ParallACT_data_and_code.md: the coordination protocol lives in the prompt, not the channel: the same send and receive scripts are framed as free messaging or as mandatory sync points (send plan and interfaces first, read peers' before any interface decision) (unmeasured here; the case to avoid)
- sources/repos/Dicklesworthstone__claude_code_agent_farm.md: a cooperating mode has agents read and write an active-work registry, planned-work queue and completed-work log, kept up by the prompt alone; the README claims 20+ agents work without conflicts (unmeasured)

## History
- 2026-11-17 b120: created from the CooperBench repo study; single-writer-agents keeps one writer and says nothing about what makes several writers work
- 2026-11-17 b120: blocking-questions-held-unanswered (evidence+) attached from the CooperBench repo study; statement unchanged
- 2026-11-17 b120: coordination-ablation-sharing-carries-value (evidence+) attached from the CooperBench repo study; statement unchanged
- 2026-11-17 f-b120: verifier b120 (log 16803): now a partial of share-full-traces-between-agents, overlaps relation on both sides; prior-edit-history-doubled-overwrites attached as evidence-, so the statement says seeing others' work 'can carry' rather than 'carries' the coordination
- 2026-11-17 b128: refined with the Central Agentic Ops repo study; statement unchanged
- 2026-11-18 b151: Implementations line from the mu repo study; statement unchanged
- 2026-11-18 b153: Implementations line from the ParallACT repo study; statement unchanged
- 2026-11-18 f-b150: overlaps relation to shared-roster-lets-agents-pick-roles (verifier b150, log 20012); statement unchanged
- 2026-11-18 f-b153: verifier b153 (log 20361): sync-point framing over one message channel is still messaging, which the idea says does not carry coordination; rm206__ParallACT_data_and_code line marked the case to avoid; statement unchanged
- 2026-11-18 b159: child shared-view-ranking-steers-contribution created from the agentbridge repo study; statement unchanged
- 2026-11-18 c: shared-view-ranking-steers-contribution demoted to technique shared-view-ranking-steers-contribution, attached here ('Applied to a shared view many agents build on': 'a view ranked by impact can concentrate their work' is a condition on how the parent's shared view is built, not a separate choice.)
- 2026-11-24 b182: Implementations line from the claude_code_agent_farm repo study; statement unchanged
- 2026-11-26 harness-engineering closeout: statement and name replaced per the owner's walkthrough answer on harness-engineering/8 (sources/owner/2026-11-26-walkthrough-harness-engineering-8-concurrent-work.md); reviewer-accepted wording (review/harness-engineering-8-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
- 2026-11-26 harness-engineering closeout: metadata aligned with the approved harness-engineering decisions (review/harness-engineering-closeout-metadata-2026-11-26.json): relation why (to single-writer-agents); relation why (to share-full-traces-between-agents); relation why (to shared-roster-lets-agents-pick-roles)
