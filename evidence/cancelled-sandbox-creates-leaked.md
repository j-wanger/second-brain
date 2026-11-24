---
name: An open-source sandbox manager left sandboxes running after most cancelled creates
kind: finding
attached_to:
  - {to: bound-helper-process-footprint, as: evidence+}
---
OpenSandbox left sandboxes running for 191 of 215 cancelled creates, and in a stress test 5,904 pods were removed only by garbage collection at teardown.

## Sources
- sources/web/arxiv-2610-39711.md: Sandman paper, one cluster, open-source managers configured by the authors; Sandman's provider instead finishes creates after caller cancellation and runs cleanup on every exit, including a second cancellation, but does not sweep ownerless pods, so unknown leak paths stay uncovered

## History
- 2026-11-24 b184: created; evidence+ on bound-helper-process-footprint: resources started for an agent's tool calls kept running after the caller gave up
