---
name: On resume, send the first prompt only to an empty history
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
When an agent is resumed by re-running the same entrypoint with a session id, reload that session file and queue the initial prompt only if the history holds no non-system messages, so a resume never resends it.

## Sources
- sources/repos/continuedev__continue.md: extensions/cli/src/commands/serve.ts with loadOrCreateSessionById; unmeasured

## History
- 2026-11-17 b120: created from the Continue repo study
