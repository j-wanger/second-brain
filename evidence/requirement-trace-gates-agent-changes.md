---
name: Gate agent changes with a requirement trace in CI
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Run a deterministic trace over specs, code and tests in CI and fail the build when a requirement-to-implementation-to-test link is broken; the agent instruction file tells agents to run the same trace on every change.

## Sources
- sources/repos/itsallcode__openfasttrace.md: build.yml runs oft-self-trace.sh, which exits with the trace status; AGENTS.md says to review all changes with it (unmeasured)

## History
- 2026-11-17 b133: created from the OpenFastTrace repo study
