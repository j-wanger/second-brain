---
name: A supervisor restarts agents from patterns and silence in their logs
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
An outside supervisor tails each agent's log and restarts its loop fresh when a line shows context overflow or malformed JSON, or when an agent that has logged output goes 120 seconds without a new line.

## Sources
- sources/repos/ghuntley__sup.md: sup/src/main.rs, a Ctrl-C and rerun in the agent's tmux pane; unmeasured

## History
- 2026-11-17 b127: created from the sup repo study; session-supervisor-restarts-and-reaps restarts on exit, recovery-by-stall-cause grades the restart by cause
