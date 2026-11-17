---
name: "Take over a crashed session on queue redelivery, without heartbeats"
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
On queue redelivery, judge the newest commit's anchor once (closed writer, passed deadline, dead process) and either resume the session or acknowledge it as covered; no heartbeat service is needed.

## Sources
- notes/items/gh-vercel-labs-durable-harness.md: wakeHandler; not run

## History
- 2026-11-17 b69: created from vercel-labs/durable-harness
