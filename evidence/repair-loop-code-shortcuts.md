---
name: "A model repair loop handles timeouts and failing assertions by code"
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
In a model test-repair loop, drop at once a test that timed out, since it will on every attempt; strip strict-xfail markers by code; delete a failing inferred assertion rather than have the model make it vacuous.

## Sources
- sources/repos/se2p__pynguin.md: Pynguin refinement/pipeline.py; unmeasured

## History
- 2026-11-18 b154: created from the Pynguin repo study
