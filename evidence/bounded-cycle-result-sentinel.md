---
name: A watch agent runs bounded cycles ending in a result line
kind: technique
attached_to:
  - {to: one-unit-per-fresh-session, as: technique}
---
A long-lived agent never sleeps or polls inside its harness: each fresh cycle reconciles once from durable state and prints a final-line result sentinel; the supervisor sleeps outside, relaunches, and retries a missing or malformed sentinel with backoff.

## Sources
- sources/repos/NVIDIA__OpenShell.md: scripts/agents runtime supervisor.sh and README; the state store is left to each agent (GitHub labels and reviews for its maintainer agent); unmeasured

## History
- 2026-11-17 b100: created from the OpenShell repo study
