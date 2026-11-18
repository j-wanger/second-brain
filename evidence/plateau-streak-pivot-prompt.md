---
name: Plateau streak fires a pivot prompt
kind: technique
attached_to:
  - {to: steer-stalls-with-questions, as: technique}
---
Count evaluations since the last score that beat an anchor by epsilon, with grader errors counting; at a threshold, with a cooldown, send a pivot prompt asking whether ideas were ruled out by evidence or reluctance.

## Sources
- sources/repos/proteus-evolve__Proteus.md: proteus/methods/coral heartbeat and pivot prompt; the prompt demands at least 3 evals on a chosen direction; unmeasured

## History
- 2026-11-18 b150: created from the Proteus repo study
