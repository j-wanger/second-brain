---
name: Showing the agent a notice counted as a false positive
kind: finding
attached_to:
  - {to: state-the-score-definition, as: evidence+}
---
A guard that showed its notifications to the agent scored 18 false positives against 1 with notifications hidden, mostly from visible notices, under a metric counting a discouraged compliant agent as a false positive.

## Sources
- sources/repos/eunomia-bpf__ActPlane.md: rq2-fp-attribution.md; the only opaque false positive was a kill, which cannot be hidden; the published judge definition is ambiguous for one case

## History
- 2026-11-17 b124: created from the ActPlane repo study
- 2026-11-19 b169: moved from check-the-scoring-instrument to state-the-score-definition (consolidation): member of the new idea state-the-score-definition
