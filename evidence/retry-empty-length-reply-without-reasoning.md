---
name: Retry an empty length-capped reply once with reasoning off
kind: technique
attached_to:
  - {to: thinking-can-eat-the-reply-cap, as: technique}
---
Treat an empty reply with finish reason length from a reasoning model as a failure: log it and retry once with reasoning off, within the batch's send budget, and give reasoning its own cap on top of the answer's.

## Sources
- sources/repos/thedotmack__claude-mem.md: src/services/worker/reasoning-budget.ts; the observer otherwise stores nothing

## History
- 2026-11-18 b159: created from the claude-mem repo study
