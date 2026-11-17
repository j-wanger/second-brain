---
name: Coverage from a test-writing loop flattened after about 10 iterations
kind: finding
attached_to:
  - {to: limits-outside-the-agent, as: evidence+}
---
In an agent loop writing tests for large files, coverage gains flattened after about 10 iterations, at about $0.04 per iteration, under a 25-iteration cap.

## Sources
- notes/items/arxiv-org-abs-2503-14713.md: TestForge, Fig 4

## History
- 2026-11-17 b79: created from TestForge; turns past the knee buy little, so a fixed cap held outside the agent bounds them
