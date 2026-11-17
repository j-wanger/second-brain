---
name: Inputs past a scale falsely failed correct code
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
For GPU kernel checks, signed random inputs stayed safe up to scale about 100 and falsely failed correct kernels at about 300; same-sign inputs stayed safe past 1000.

## Sources
- notes/items/arxiv-org-abs-2609-22220.md: validity gate measurement, section 3 C2

## History
- 2026-11-16 b56: created from the KernelBench checker study
