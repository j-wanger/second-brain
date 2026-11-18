---
name: "Await durable-log acknowledgements only before effects that must not repeat"
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Pipeline writes to the durable log and wait for acknowledgements only at barriers, before an effect that must not run twice or before giving up the session; a driver whose oldest unacknowledged write passes 5000 ms demotes itself.

## Sources
- sources/repos/vercel-labs__durable-harness.md: packages/harness-world/src/driver.ts, RUN_AHEAD_DEMOTE_MS; no demotion while a replay-never effect runs (unmeasured)

## History
- 2026-11-18 b162: created from a second durable-harness note; relaxes write-then-apply to the points where a lost write would cause a repeat
