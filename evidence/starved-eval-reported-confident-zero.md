---
name: An overloaded eval proxy reported a near-zero score with no error
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
At concurrency 300 a proxy queued rather than served: 292 of 300 rollouts timed out with a median six-message trace, and validation measured 0.0067 with nothing objecting. Timeouts were then routed to the infrastructure-error path.

## Sources
- sources/repos/skillberry-ai__cap-evolve.md: docs/RESULTS.md; one run on tau2 airline with one model through one proxy

## History
- 2026-11-18 b156: created from the cap-evolve repo study
