---
name: A kill matrix split a checker patch's gain into its parts
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
A mutant-by-input kill matrix split a rival checker patch's gain into +4.0 points from inputs and +4.5 from tolerance, and showed a published fuzzer rejected correct kernels 107 times.

## Sources
- notes/items/arxiv-org-abs-2609-22220.md: sections 4-5; more than 120,000 mutant-by-input cells

## History
- 2026-11-16 b56: created from the KernelBench checker study
