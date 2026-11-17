---
name: An artifact is done when its file exists; ready ones come in declared order
kind: technique
attached_to:
  - {to: one-unit-per-fresh-session, as: technique}
---
Model planning artifacts as a dependency graph: an artifact is done when its output file exists, and the tool returns ready artifacts in declaration order, so the first one is what the agent writes next.

## Sources
- sources/repos/Fission-AI__OpenSpec.md: state.ts and graph.ts; unmeasured

## History
- 2026-11-17 b93: created from the OpenSpec repo study
