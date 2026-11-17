---
name: A supervisor drives the optimizer session turn by turn and stops it
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
A supervisor resumes one optimizer agent session turn by turn with a short continuation prompt, aborts if the session identity changes, stops after three consecutive failed turns, and checks completion against required evaluations, not a marker file.

## Sources
- sources/repos/HuangShengZeBlueSky__dsh-harness-evolution.md: src/dsh_evolve/keeper.py (unmeasured)

## History
- 2026-11-17 b95: created from the dsh-harness-evolution repo study
