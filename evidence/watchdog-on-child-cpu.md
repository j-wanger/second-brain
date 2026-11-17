---
name: Judge a worker's liveness by its CPU, not the wall clock
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
A watchdog judges a worker by the CPU its child processes use, not by wall-clock time, so a parked or suspended supervisor cannot make it kill a healthy worker.

## Sources
- notes/items/gh-anthropics-claude-code-issues-92264.md: the note's design check of a builder watchdog against the park

## History
- 2026-11-16 b65: created from the Claude Code idle-session park issue
