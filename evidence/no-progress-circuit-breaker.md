---
name: Open a loop's circuit breaker on self-reported no-progress iterations
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Parse a status block the agent emits each loop iteration; progress means files modified or tasks completed. 2 iterations without progress warn, 3 open the breaker, as do 5 iterations of failing tests or a BLOCKED status.

## Sources
- sources/repos/Ark0N__Codeman.md: src/ralph-status-parser.ts (unmeasured); progress is the agent's own report
- sources/repos/frankbria__ralph-claude-code.md: lib/circuit_breaker.sh opens after 3 no-progress loops, 5 same-error loops or 2 with permission denials, goes half-open after 2 no-progress loops, and retries after a 30-minute cooldown

## History
- 2026-11-17 b88: created from the Codeman repo
- 2026-11-17 b125: Sources line added from the Ralph repo study
