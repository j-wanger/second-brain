---
name: Enforce spend and stop limits outside the agent
aliases: [external spend cap, supervisor stop]
kind: principle
parent: null
hubs:
  - {hub: agent-changes-what-steers-it, role: primary}
relations:
  - {to: independent-verifier, type: supports, why: "the agent does not decide its own limits, as the maker does not judge its own work"}
---
An agent that can schedule its own next task needs its budget and stop switch held by something it cannot change. Otherwise spend is open-ended.

## Implementations
- notes/items/arxiv-org-abs-2608-08311.md: Ouroboros free evolution queues its own next cycle; the external spend cap and supervisor-level stop are what bound it

## History
- 2026-11-15 b3: created from Ouroboros
- 2026-11-16 s2: hub review v2 applied (signed off): hub agent-changes-what-steers-it
