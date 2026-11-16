---
name: At the turn limit, the runner asks once to wrap up, then aborts
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
The runner, not the agent, holds the turn limit: at the limit it sends one "wrap up immediately" message, then hard-aborts the run after a fixed number of grace turns.

## Sources
- notes/items/gh-tintinweb-pi-subagents.md: pi-subagents' runner steers once at maxTurns and aborts after 5 grace turns; read, not run

## History
- 2026-11-16 b15: created from tintinweb/pi-subagents
