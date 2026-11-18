---
name: Telling agents to use shared memory first raised cross-scope reads, not passes
kind: finding
attached_to:
  - {to: agent-reads-with-askers-access, as: evidence+}
  - {to: memory-can-raise-task-outcomes, as: evidence-}
---
Told to consult a shared memory first, three harnesses called it in 66 to 75 of 75 trials with no detectable pass change; trials with cross-scope reads rose from 7, 5 and 1 to 19, 16 and 9.

## Sources
- sources/repos/garrytan__g-harness-evals.md: findings/2026-11-01-gbrain-first; one model, 15 held-out tasks; the cross-scope rises do not survive Holm; all added ones came through the bot-wide search

## History
- 2026-11-17 b126: created from the g-harness-evals repo study
