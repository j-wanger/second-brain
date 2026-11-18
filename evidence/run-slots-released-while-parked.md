---
name: Active-run caps free the slot of a run waiting for approval
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Admit agent runs against per-user and per-organization caps on active runs; a run parked for approval holds no slot, parked approvals expire after 24 hours, and a periodic reconciler fails stale runs nobody reopens.

## Sources
- sources/repos/langfuse__langfuse.md: web/src/features/in-app-agent/server/runCapacity.ts, tunables.ts and the integrity runner, so a conversation nobody opens cannot hold a slot forever (unmeasured)

## History
- 2026-11-18 b138: created from the langfuse repo study
