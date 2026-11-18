---
name: Switch to a short grace timeout once the agent signals completion
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Once the agent's completion signal appears, replace the long idle timeout (600 s) with a short one (60 s) that resets on each output line; on expiry, end the run as a success with a warning, keeping commits.

## Sources
- sources/repos/mattpocock__sandcastle.md: src/Orchestrator.ts and docs/guide/iterations.md; trailing usage and structured-output lines are still captured (unmeasured)

## History
- 2026-11-18 b139: created from the Sandcastle repo study
