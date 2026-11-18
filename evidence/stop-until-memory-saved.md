---
name: Block the stop until memory-worthy work has been saved
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
A stop hook blocks the turn's end when the agent recorded a decision, handed off a task or changed many files but saved no memory; saving clears the signal, and a cursor re-triggers only on new work.

## Sources
- sources/repos/sumanyumuku98__Nerveplane.md: src/cli/stop-check.ts and src/core/checkpoint.ts; loop-safe via stop_hook_active and an 8-block cap (unmeasured)

## History
- 2026-11-18 b158: created from the Nerveplane repo study
