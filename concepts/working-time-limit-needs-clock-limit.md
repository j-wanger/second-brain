---
name: A working-time limit needs a clock-time limit beside it
aliases: [working limit, time spent waiting excluded]
kind: principle
parent: null
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations:
  - {to: retry-budget-not-a-time-bound, type: overlaps, why: "shared: a budget that is not counted in clock time does not bound clock time; this one is about a limit that excludes retries and waits"}
---
A limit on working time, which excludes time spent retrying or waiting on shared resources, does not bound clock time. Set a clock-time limit beside it.

## Implementations
- sources/repos/UKGovernmentBEIS__inspect_ai.md: Inspect's working-time limit excludes rate-limit retries and waits on shared resources, so its docs say always to set a clock-time limit beside it (unmeasured)

## History
- 2026-11-17 f-b107: created (verifier b107, log 15353): the Inspect line on retry-budget-not-a-time-bound was a related idea, not the same one; moved here as a partial with an overlaps relation
