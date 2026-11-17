---
name: Cluster skill proposals and merge each cluster into one general skill
kind: technique
attached_to:
  - {to: capture-now-organize-later, as: technique}
---
Collect skill proposals first, then cluster those editing the same skills, and new-skill proposals by similarity; a merge agent strips case details and writes one general skill per cluster. Removing this step dropped F1 from 0.31 to 0.27.

## Sources
- notes/items/arxiv-org-abs-2608-06153.md: GSE consolidation, section 3.3.1, Algorithm 1; ablation on about 12 held-out cases per fold, one run, so the gap may be noise

## History
- 2026-11-16 f-b56: created (verifier b56, missed item): GSE states and ablates consolidation as its answer to a bank fragmenting into narrow rules, and no evidence item held the technique
