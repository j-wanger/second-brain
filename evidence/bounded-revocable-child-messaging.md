---
name: Parent-child agent messages are bounded and revoked on cancel
kind: technique
attached_to:
  - {to: delegation-never-raises-authority, as: technique}
---
Bound parent-child agent messaging: at most four open requests per job, 48 KiB and 1,992 lines per message; cancelling a job revokes its communication token, and a parent's request cannot grant the child tools it lacked at spawn.

## Sources
- sources/repos/narumiruna__pi-extensions.md: pi-subagents message-broker.ts, messaging.md and the using-pi-subagents skill; unmeasured

## History
- 2026-11-18 b143: created from the pi-extensions repo study
