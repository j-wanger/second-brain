---
name: Label each trace record exact or inferred
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Mark each trace record as exact or inferred, such as a request and response paired without a transport handle, so a verdict built on the trace carries whether its evidence was complete.

## Sources
- notes/items/gh-eunomia-bpf-agentsight.md: AgentSight keys a connection on pid, process start, TLS library and transport handle; captures without a handle are labelled inferred and the docs say not to read them as exact
- sources/repos/eunomia-bpf__agentsight.md: analysis skills label each field observed, inferred or missing, and missing evidence is never written as the behaviour not happening

## History
- 2026-11-17 b77: created from AgentSight
- 2026-11-17 b124: Sources line from the AgentSight repo study
