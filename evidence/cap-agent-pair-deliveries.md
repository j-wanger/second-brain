---
name: Cap messages between each pair of agents and per turn
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
The hub bounds agent-to-agent message loops twice: at most 12 deliveries per ordered agent pair per hour in a sliding window, with drops logged, and at most 10 sends per turn as a backstop against a looping model.

## Sources
- sources/repos/enes-alatas__spool.md: stormLimit in router.go and SendCapPerTurn in send.go

## History
- 2026-11-17 b123: created from the spool repo study
