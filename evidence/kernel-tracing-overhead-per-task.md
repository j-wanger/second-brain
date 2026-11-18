---
name: Kernel tracing of a coding agent added a few percent run time
kind: finding
attached_to:
  - {to: records-out-of-the-agents-reach, as: evidence+}
---
Tracing a coding agent from the kernel added 3.4%, 4.9% and 0.4% run time on three tasks, 2.9% on average, over 3 runs each; the 4.9% gap was smaller than that run's standard deviation.

## Sources
- sources/repos/eunomia-bpf__agentsight.md: docs/experiment case study, one agent version on one repo; the README claims under 3% CPU overhead with no workload given, which two of the three tasks exceed

## History
- 2026-11-17 b124: created from the AgentSight repo study
