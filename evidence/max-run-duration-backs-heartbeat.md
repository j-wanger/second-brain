---
name: A maximum run duration backs the heartbeat check
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Fail a durable agent run on read when its heartbeat is stale, and also when it has run past a maximum duration since claim, since a hung tool can keep renewing a healthy heartbeat forever.

## Sources
- sources/repos/langfuse__langfuse.md: packages/shared/src/in-app-agent/server/tunables.ts, stale heartbeat 60_000 ms and maximum run duration 15 minutes (unmeasured)

## History
- 2026-11-18 b138: created from the langfuse repo study; liveness-as-pure-functions and heartbeat-hang-limit-scaled-to-job judge staleness only, this one adds a clock backstop for a live but hung run
