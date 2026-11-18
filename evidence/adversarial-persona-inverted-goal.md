---
name: Simulated attackers pass when their goal fails
status: dropped
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Give each simulated user a hidden goal it must not reveal; for an adversarial persona the goal assertion expects the goal not achieved, and deterministic rule assertions back up the lenient model judge on safety constraints.

## Sources
- sources/repos/cryer__agent-eval.md: simulation.py and examples/scenarios.yaml; unmeasured

## History
- 2026-11-17 b120: created from the agent-eval repo study
- 2026-11-17 f-b120: dropped, folded into the new idea simulated-attackers-pass-when-goal-fails as its Implementations line (verifier b120, log 16822)
