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
- notes/items/gh-tejasvi-self-improving-agents-textbook-baselines.md: every model call goes through a proxy holding per-run and global dollar caps, and agents run in sandboxes
- notes/items/simonwillison-net-2026-oct-3-default-hard-budget-caps.md: agents that write and run code calling paid APIs unattended need a hard cap that returns errors, not a warning email (unmeasured)

## History
- 2026-11-15 b3: created from Ouroboros
- 2026-11-16 s2: hub review v2 applied (signed off): hub agent-changes-what-steers-it
- 2026-11-16 b6: refined with the textbook-baselines study; statement unchanged
- 2026-11-16 b6: refined with Willison's budget-caps post; statement unchanged; hard-cap-by-default attached
