---
name: Fixed-count retries of a stalled agent spent hours for nothing
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
A workflow runtime retried a stalled agent five times, spending 5.2 h and 1.79M tokens for zero output; liveness was apparently judged by committed transcript events, so a long generation or tool call looked dead.

## Sources
- notes/items/gh-anthropics-claude-code-issues-75036.md: issue 63698, reporter observation and inference, unverified

## History
- 2026-11-16 b20: created from the agent stall-watchdog issue
