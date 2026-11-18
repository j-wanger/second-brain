---
name: Hold the agent's input open while its stop reports pending work
kind: technique
attached_to:
  - {to: turn-end-is-not-work-end, as: technique}
---
A stop hook records pending work (scheduled wakeups, crons, background tasks) on every stop; on a success result the runner keeps the agent's input open while any remain, so the wakeup turn runs. Error results always close.

## Sources
- sources/repos/cyrusagents__cyrus.md: ClaudeRunner.ts; a backgrounded shell process stays invisible to it by design

## History
- 2026-11-17 b121: created from the Cyrus repo study
