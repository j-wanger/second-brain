---
name: Write liveness checks as pure functions with an injected clock
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Write heartbeat, timeout and circuit-breaker decisions as pure functions taking the clock as input, and have an alarm apply them idempotently; a heartbeat every 30 s makes a sandbox stale after 90 s.

## Sources
- notes/items/gh-open-inspect-background-agents.md: packages/control-plane/src/sandbox/lifecycle/decisions.ts and session/alarm/handler.ts

## History
- 2026-11-16 b37: created from Open-Inspect background agents
