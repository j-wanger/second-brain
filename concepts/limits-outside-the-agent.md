---
name: Enforce spend and stop limits outside the agent
aliases: [external spend cap, supervisor stop]
kind: principle
parent: null
hubs:
  - {hub: agent-loop-control, edge: used_for, part: "stopping a self-scheduling agent", conditions: "agents that can queue their own next task", evidence: "Ouroboros: free evolution ran 161 days at $110.6K; spend cap and stop sit at the supervisor", cost: "a supervisor process"}
  - {hub: agent-cost-latency, edge: used_for, part: "bounding total spend", conditions: null, evidence: "same", cost: null}
relations:
  - {to: independent-verifier, type: supports, why: "the agent does not decide its own limits, as the maker does not judge its own work"}
---
An agent that can schedule its own next task needs its budget and stop switch held by something it cannot change. Otherwise spend is open-ended.

## Implementations
- notes/items/arxiv-org-abs-2608-08311.md: Ouroboros free evolution queues its own next cycle; the external spend cap and supervisor-level stop are what bound it

## History
- 2026-11-15 b3: created from Ouroboros
