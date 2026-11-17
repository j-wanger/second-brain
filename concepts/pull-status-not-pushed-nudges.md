---
name: Let the agent pull runtime status rather than pushing it at intervals
aliases: [pull beats push for status, time-left tool]
kind: pattern
parent: memory-timing-schedule
hubs:
  - {hub: context-budget, role: primary}
relations:
  - {to: scaffolding-expires-with-the-model, type: supports, why: "fixed-interval reminders are the kind of aid that can constrain a strong model"}
---
Applied to runtime status such as time left and hardware use: give the agent a tool it calls when it wants it, rather than pushing reminders at fixed intervals. In one study the pulled tool helped and fixed pushes hurt.

## Implementations
- notes/items/machinelearning-apple-com-research-harness-autonomous-ml-engineering.md: a minimal ML-engineering harness adds a system tool reporting hardware, utilization and time left; pushed time nudges at fixed shares of the budget were tested as an alternative

## History
- 2026-11-16 b61: created from Apple's minimal ML-engineering harness paper; memory-timing-schedule covers when memory acts, not runtime status
