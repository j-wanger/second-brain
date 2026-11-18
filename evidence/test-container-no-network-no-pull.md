---
name: "Model-written tests run in a locked-down container that never pulls"
kind: technique
attached_to:
  - {to: fixed-boundary-over-approvals, as: technique}
---
Run model-written tests in a container with no network and no image pull at test time (an absent image means the prover is down), CPU, memory and process limits, all capabilities dropped, no-new-privileges and a read-only root.

## Sources
- sources/repos/saphan-ai__proven.md: Proven internal/testrun/container.go; unmeasured
- sources/repos/yausankit__clr-bench.md: harness/runtime/self/evaluator.py runs agent-written programs with --network none, --read-only, --cap-drop ALL, no-new-privileges, 2g memory and 128 pids; image pulling not shown (unmeasured)

## History
- 2026-11-18 b154: created from the Proven repo study
- 2026-11-18 b164: Sources line from the CLR-Bench repo study
