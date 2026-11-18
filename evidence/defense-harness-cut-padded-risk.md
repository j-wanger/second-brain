---
name: A defense harness with self-pruning halved risky actions under padded context
kind: finding
attached_to:
  - {to: learn-the-context-policy, as: evidence+}
---
On two padded long-context scenarios, base Claude took the risky action in 63% (126/200) against 28.5% (57/200) under an older defense harness that also let the model prune its context.

## Sources
- sources/repos/kenneth-ge__claybuddy.md: README results table; the harness also ran other interventions, so the gain is not attributed to pruning; two scenarios, one model

## History
- 2026-11-18 b135: created from the ClayBuddy repo study
