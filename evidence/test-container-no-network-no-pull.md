---
name: "Model-written tests run in a locked-down container that never pulls"
kind: technique
attached_to:
  - {to: fixed-boundary-over-approvals, as: technique}
---
Run model-written tests in a container with no network and no image pull at test time (an absent image means the prover is down), CPU, memory and process limits, all capabilities dropped, no-new-privileges and a read-only root.

## Sources
- sources/repos/saphan-ai__proven.md: Proven internal/testrun/container.go; unmeasured

## History
- 2026-11-18 b154: created from the Proven repo study
- 2026-11-18 b164: Sources line from the CLR-Bench repo study
- 2026-11-18 f-b164: CLR-Bench line moved to fixed-boundary-over-approvals (verifier b164, log 21748): the source shows neither the no-pull rule nor CPU limits, so it does not support this statement
