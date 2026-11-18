---
name: An unattended worker halts as blocked; the orchestrator routes on its status field
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
An unattended build worker halts with status blocked and a stated reason once its review-repair loop exceeds 5 iterations; the orchestrator reads status fields in the plan file, not chat output, and treats blocked as a routing signal.

## Sources
- sources/repos/bmad-code-org__BMAD-METHOD.md: BMAD-METHOD bmad-build-auto step-04-review.md and the autonomous-loops doc; unmeasured

## History
- 2026-11-17 b117: created from the BMAD-METHOD repo study
