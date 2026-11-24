---
name: Seeing each other's work, not messaging, coordinates parallel writers
aliases: [shared work view, code sharing over messaging]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: work-split-across-agents, role: primary}
relations:
  - {to: single-writer-agents, type: overlaps, why: "shared: parallel writers on one task fail to integrate; differs: that one keeps one writer, this one says what helps when several write: a view of each other's work, not messages"}
  - {to: share-full-traces-between-agents, type: overlaps, why: "shared: agents on one task need each other's actual work, not messages; differs: that one passes earlier traces along in sequence, this one gives parallel writers a live view of each other's work"}
  - {to: shared-roster-lets-agents-pick-roles, type: overlaps, why: "shared: a record every agent reads carries the coordination; differs: this one is a view of each other's actual work, that one a roster of the roles each has taken"}
---
When several agents write parts of one change, letting each see the others' actual work, such as a shared scratchpad, task list or git remote, can carry the coordination; messages alone do not, and can leave two agents below one.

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
