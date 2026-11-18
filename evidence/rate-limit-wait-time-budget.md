---
name: Wait out rate limits inside the tool under a total time budget
kind: technique
attached_to:
  - {to: working-time-limit-needs-clock-limit, as: technique}
---
Wait out a rate-limited tool call's retry-after inside the tool, under a total wait budget per operation (60 seconds), and tag the metric so a rate limit absorbed is told apart from one that killed the turn.

## Sources
- sources/repos/langfuse__langfuse.md: worker/src/features/in-app-agent/runtime/mcpRateLimitWait.ts (unmeasured)

## History
- 2026-11-18 b138: created from the langfuse repo study; the budget is total time per operation, not a retry count
