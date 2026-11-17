---
name: An official checker's misses varied heavily by fault family
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
  - {to: no-weighted-composite-score, as: evidence+}
---
On 7,384 witnessed mutants, the official KernelBench checker missed 16.9%, but misses ranged from 8.7% for arithmetic faults and 27.8% for synchronization to 78.6% for precision.

## Sources
- notes/items/arxiv-org-abs-2609-22220.md: sections 4-5; 124 deterministic rules in six families

## History
- 2026-11-16 b56: created from the KernelBench checker study
