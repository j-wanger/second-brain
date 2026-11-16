---
name: Failure curation beat the base optimizer on two benchmarks and tied on one
kind: finding
attached_to:
  - {to: reflect-only-on-fixable-failures, as: evidence+}
---
Curated reflection beat the base optimizer on one web benchmark (seed 73.1, base 79.5, curated 84.5) and on an app benchmark (27.8 to 46.2), and tied it on a third (82.9).

## Sources
- notes/items/arxiv-org-abs-2610-37651.md: Sec. 4; average of 5 runs with large standard deviations; modest gains outside one benchmark

## History
- 2026-11-16 b19: created from GEPA-Curator
