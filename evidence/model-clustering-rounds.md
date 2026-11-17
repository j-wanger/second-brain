---
name: Cluster transcripts in rounds until few are unassigned
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
A model proposes cluster descriptions from a seeded sample, judges every item-cluster pair yes or no, drops clusters overlapping a bigger one, and reruns on unassigned items until fewer than 5% remain.

## Sources
- notes/items/gh-transluceai-docent.md: Docent multi_round_clustering.py; thresholds (0.4 to 0.5 overlap, 300-item sample, 5%) are hand-picked, it makes one model call per item and cluster, and its output is a description, not a test
- sources/repos/TransluceAI__docent.md: second study of the repo: overlap pruning at 0.4, re-proposals told to avoid earlier centroids, stop below 0.05 of items unassigned

## History
- 2026-11-16 b24: created from Docent
- 2026-11-17 b107: Sources line from the Docent repo study
