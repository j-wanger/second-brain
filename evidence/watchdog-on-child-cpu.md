---
name: Judge a worker's liveness by its CPU, not the wall clock
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
A watchdog judges a worker by the CPU its child processes use, not by wall-clock time, so a parked or suspended supervisor cannot make it kill a healthy worker.

## Sources
- notes/items/gh-anthropics-claude-code-issues-92264.md: the note's design check of a builder watchdog against the park
- notes/items/arxiv-org-abs-2604-13759.md: a flat-CPU stall watchdog sampling only the agent process's own pid killed two builds whose test suite ran in a detached child (one observed incident)

## History
- 2026-11-16 b65: created from the Claude Code idle-session park issue
- 2026-11-17 b74: Sources line from the Cognitive Companion note
