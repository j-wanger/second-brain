---
name: Run the checker after each write and feed errors back
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
After the agent writes a proof file, a hook runs the compiler, asks a small local prover model for hints, and feeds the errors plus hints back to the agent, keeping them for the stop hook.

## Sources
- sources/repos/parcadei__Continuous-Claude-v3.md: compiler-in-the-loop.ts (unmeasured)

## History
- 2026-11-18 b148: created from the Continuous-Claude-v3 repo study
