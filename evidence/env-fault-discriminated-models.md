---
name: An environment defect penalized models unequally
kind: finding
attached_to:
  - {to: separate-environment-faults, as: evidence+}
---
With cargo missing from the sandbox PATH, one model wrote Rust for a whole task without ever compiling and ran zero tests, while a model that searched for cargo recovered.

## Sources
- sources/repos/cooperbench__CooperBench.md: CHANGELOG.md; one pair, an anecdote

## History
- 2026-11-17 b120: created from the CooperBench repo study
- 2026-11-19 b169: moved from check-the-scoring-instrument to separate-environment-faults (consolidation): member of the new idea separate-environment-faults
