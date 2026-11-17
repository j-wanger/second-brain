---
name: Coordinate agents so any one can vanish
aliases: [resilient to agent death, no ringleader agent]
kind: principle
parent: null
hubs:
  - {hub: work-split-across-agents, role: primary}
relations:
  - {to: parallel-tasks-collide-in-shared-files, type: supports, why: "claims that expire keep a crashed agent's reservation from blocking the others' files"}
---
When agents coordinate, any of them can vanish mid-task through context overflow, a crash or a reset. Hold claims as leases that expire and can be reclaimed, and give no single agent a role whose loss stops the rest.

## Implementations
- sources/repos/Dicklesworthstone__mcp_agent_mail_rust.md: identities are semi-persistent, file claims are expiring advisory leases chosen over hard locks so stale claims can be reclaimed, and no coordinator agent is a single point of failure (unmeasured)

## History
- 2026-11-17 b92: created from the mcp_agent_mail_rust repo study; no idea states that multi-agent coordination must survive any agent's death
