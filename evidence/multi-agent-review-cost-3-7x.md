---
name: Multi-agent review added under 3 points at 3.68x cost
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
  - {to: fan-out-only-for-separable-work, as: evidence+}
---
Self-refine, ensembles and sub-agents added +2.8 points on average at 3.68x cost; one harness spawned 9.0 sub-agents per review run, raising cost sharply.

## Sources
- notes/items/arxiv-org-abs-2610-13668.md: Section 4.6; one model for the multi-agent comparison

## History
- 2026-11-16 b65: created from the code review agent bug-detection benchmark
