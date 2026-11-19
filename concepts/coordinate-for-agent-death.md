---
name: Coordinate agents so any one can vanish
aliases: [resilient to agent death, no ringleader agent]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: work-split-across-agents, role: primary}
relations:
  - {to: parallel-tasks-collide-in-shared-files, type: supports, why: "claims that expire keep a crashed agent's reservation from blocking the others' files"}
---
When agents coordinate, any of them can vanish mid-task through context overflow, a crash or a reset. Hold claims as leases that expire and can be reclaimed, and give no single agent a role whose loss stops the rest.

## Implementations
- sources/repos/Dicklesworthstone__mcp_agent_mail_rust.md: identities are semi-persistent, file claims are expiring advisory leases chosen over hard locks so stale claims can be reclaimed, and no coordinator agent is a single point of failure (unmeasured)
- sources/repos/githubnext__gh-cao.md: a proposed ledger keeps Work as immutable intent and binds each Claim to one worker at an exact git SHA; a retry creates a new Claim instead of mutating the old one (proposed, unmeasured)

## History
- 2026-11-17 b92: created from the mcp_agent_mail_rust repo study; no idea states that multi-agent coordination must survive any agent's death
- 2026-11-17 b120: peer-liveness-by-expiring-key (technique) attached from the CooperBench repo study; statement unchanged
- 2026-11-17 b120: dead-peer-waits-and-false-sends (evidence+) attached from the CooperBench repo study; statement unchanged
- 2026-11-17 b128: refined with the Central Agentic Ops repo study; statement unchanged
