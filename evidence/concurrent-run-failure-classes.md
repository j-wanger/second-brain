---
name: Concurrent sub-agent runs failed mostly by budget, early stops and overwrites
kind: finding
attached_to:
  - {to: fan-out-only-for-separable-work, as: evidence+}
  - {to: single-writer-agents, as: evidence+}
---
Coding 1,062 concurrent sub-agent trajectories against matched sequential runs found 804 failure instances; the largest classes were fan-out budget exhaustion (154), early sub-agent termination (128), deliverable overwrite (120) and artifact leakage (54).

## Sources
- notes/items/arxiv-org-abs-2610-10263.md: sub-agents sharing one workspace inside one run; two annotators, kappa 0.77; no codebook found in the released artifact

## History
- 2026-11-16 b43: created from the dynamic-concurrency study
