---
name: When memory is used is a design choice of its own
aliases: [retrieval timing, exposure time, null retrieval]
kind: principle
parent: null
hubs:
  - {hub: agent-memory, edge: used_for, part: "when memory is written and read during a task", conditions: null, evidence: "survey framing; OpenClaw: the same checklist loaded at session start cut attack success over 70%, left for the agent to fetch under 10% (one model, 12 scenarios); MPBench: memory injected at every session start let 65% of poisoned writes act later vs 17% for search-on-request (two agents, not a controlled ablation); Compliance Trap (controlled, same text): persistent conflicting memory the only condition that hurt every model; placement in prompt made no difference", cost: null}
relations:
  - {to: small-always-loaded-layer, type: overlaps, why: "shared: preload vs fetch on request; differs: this is the whole schedule axis, including never and on a trigger"}
  - {to: memory-index-retrieve-read, type: supports, why: "timing is a choice at each operation"}
---
Memory can act never, once at task start, on a trigger, on the agent's request, or every step. That schedule is its own choice; short- and long-term memory are just different schedules.

## Implementations
- notes/items/arxiv-org-abs-2512-13564.md: memory survey section 2.2 derives short vs long term from when formation, evolution and retrieval run, naming null and t=0 retrieval
- notes/items/arxiv-org-abs-2604-04759.md: OpenClaw: one checklist text, loaded at start vs installed for on-request use, gave a 7x difference in effect
- notes/items/arxiv-org-abs-2606-04329.md: MPBench: an agent that injects all memory at start was far more exploitable than one that retrieves on request; timing raises effect for good and bad content alike
- notes/items/arxiv-org-abs-2607-10608.md: Compliance Trap holds memory text fixed and varies only schedule (step 1, every step, from step 3); schedule changed harm, placement in the prompt did not
- child: memory-on-retry (use memory only after a memory-free attempt fails)

## History
- 2026-11-15 b2: created from the memory survey, partial overlap with small-always-loaded-layer
- 2026-11-15 b2: refined with the OpenClaw paper; statement unchanged; first measured case where timing alone, same content, changes the effect
- 2026-11-15 s1: project content moved to consumption layer
- 2026-11-15 b3: refined with MPBench; statement unchanged; the timing that strengthens a good checklist also strengthens a poisoned entry
- 2026-11-15 b3: refined with the Compliance Trap; statement unchanged; first controlled evidence that schedule, not placement, changes harm; memory-on-retry placed as child
