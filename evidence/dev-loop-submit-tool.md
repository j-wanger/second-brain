---
name: Give a builder its dev loop as a submit tool that counts rounds
kind: technique
attached_to:
  - {to: refine-to-green-overfits, as: technique}
---
Give a builder agent a submit tool that snapshots its workspace, runs the public cases asynchronously and returns evaluator feedback. An identical digest does not consume a round, and passing does not freeze the delivery.

## Sources
- sources/repos/VectorSpaceLab__AgentSWE.md: one_stop.py; passing the two dev cases is feedback, not an instruction to stop (unmeasured)

## History
- 2026-11-17 b108: created from the AgentSWE repo
- 2026-11-17 f-b108: moved from count-feedback-rounds to refine-to-green-overfits (verifier b108, log 15395): passing the visible dev cases is feedback, not the stop signal, which is the stop-rule idea
