---
name: Make ownership recoverable when an agent vanishes
aliases: [resilient to agent death, no ringleader agent]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: work-split-across-agents, role: primary}
relations:
  - {to: parallel-tasks-collide-in-shared-files, type: supports, why: "recoverable ownership, with expiring claims as one option, keeps a crashed agent's reservation from blocking the others' files"}
---
When agents coordinate, any can vanish or return late. Make ownership recoverable: expiring claims are one option, expiry does not prove a worker stopped, and where exclusivity matters a stale worker must not overwrite newer work.

## Implementations
- sources/repos/Dicklesworthstone__mcp_agent_mail_rust.md: identities are semi-persistent, file claims are expiring advisory leases chosen over hard locks so stale claims can be reclaimed, and no coordinator agent is a single point of failure (unmeasured)
- sources/repos/githubnext__gh-cao.md: a proposed ledger keeps Work as immutable intent and binds each Claim to one worker at an exact git SHA; a retry creates a new Claim instead of mutating the old one (proposed, unmeasured)

## History
- 2026-11-17 b92: created from the mcp_agent_mail_rust repo study; no idea states that multi-agent coordination must survive any agent's death
- 2026-11-17 b120: peer-liveness-by-expiring-key (technique) attached from the CooperBench repo study; statement unchanged
- 2026-11-17 b120: dead-peer-waits-and-false-sends (evidence+) attached from the CooperBench repo study; statement unchanged
- 2026-11-17 b128: refined with the Central Agentic Ops repo study; statement unchanged
- 2026-11-26 harness-engineering closeout: statement and name replaced per the owner's walkthrough answer on harness-engineering/8 (sources/owner/2026-11-26-walkthrough-harness-engineering-8-concurrent-work.md); reviewer-accepted wording (review/harness-engineering-8-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
- 2026-11-26 harness-engineering closeout: metadata aligned with the approved harness-engineering decisions (review/harness-engineering-closeout-metadata-2026-11-26.json): relation why (to parallel-tasks-collide-in-shared-files)
