---
name: Measure divergence as the share of sample pairs whose test outcomes differ
kind: technique
attached_to:
  - {to: find-ambiguity-by-divergent-readings, as: technique}
---
For each task, compare every pair of sampled outputs; a pair conflicts if their pass or fail vectors over the fixed tests differ on any test. The conflict rate is conflicting pairs over all pairs.

## Sources
- notes/items/arxiv-org-abs-2604-21505.md: Orchid RQ2; intra-model over one model's five samples, inter-model pooled over five models

## History
- 2026-11-16 b26: created from Orchid
