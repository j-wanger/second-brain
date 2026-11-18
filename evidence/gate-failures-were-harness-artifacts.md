---
name: All four unreliable gate failures were harness artifacts
kind: finding
attached_to:
  - {to: grader-surfaces-uncertainty, as: evidence+}
---
In one end-to-end gate, four of four unreliable failures were harness artifacts presented as product defects, two costing a full investigation each; the harness now reports a transport it cannot trust as inconclusive.

## Sources
- sources/repos/reticlehq__reticle.md: apps/e2e/harness-rules.md; counted by the authors, no wider sample

## History
- 2026-11-18 b152: created from the Reticle repo study
