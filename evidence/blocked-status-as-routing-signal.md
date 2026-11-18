---
name: An unattended worker halts as blocked; the orchestrator routes on its status field
status: dropped
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
An unattended build worker halts with status blocked and a stated reason once its review-repair loop exceeds 5 iterations; the orchestrator reads status fields in the plan file, not chat output, and treats blocked as a routing signal.

## Sources
- sources/repos/bmad-code-org__BMAD-METHOD.md: BMAD-METHOD bmad-build-auto step-04-review.md and the autonomous-loops doc; unmeasured

## History
- 2026-11-17 b117: created from the BMAD-METHOD repo study
- 2026-11-17 f-b117: dropped (verifier b117: the 5-iteration cap is already review-rounds-bounded-by-arithmetic from the same BMAD file, and a cap held in the worker's own skill text is the case limits-outside-the-agent warns against)
