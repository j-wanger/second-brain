---
name: Cross-check live activity before declaring an agent stuck
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Never declare an agent stuck from one heartbeat store: check its live session activity first, since a live session with a stale store is a heartbeat-write divergence, not a hang.

## Sources
- sources/repos/gastownhall__gastown.md: docs/concepts/heartbeats.md, the tmux window_activity check; unmeasured

## History
- 2026-11-17 b127: created from the Gas Town repo study
