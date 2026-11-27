---
name: "Behaviour predicted kept merges better than text; gated merges did not reliably beat none"
kind: technique
attached_to:
  - {to: search-from-an-archive, as: technique}
---
Behaviour on examples predicted kept merges far better than prompt text did, which is not deployment quality. Merge effects were small, often comparable to seed variation, and gated merges did not reliably beat none.

## Sources
- notes/items/arxiv-org-abs-2610-34027.md: a behavioural probe waits for a plateau, skips weak or lopsided parents and ranks pairs by complementarity, the share of examples where exactly one parent is correct
- sources/repos/ChongZZZZ__GEPA_MERGE.md: adaptive_merge.py admits merge after warmup, a frontier of at least 3 and a 3-call plateau, and ranks pairs by the share of examples exactly one parent solves

## History
- 2026-11-18 c: demoted from idea merge-variants-by-behaviour: 'combining two variants ... behaviour on examples ... predicts kept merges' is a way to carry out 'draw parents from [an archive]' when two archive members are crossed, and its own statement says merge gains were within seed noise; paper and its repo count once.
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/3 (sources/owner/2026-11-27-walkthrough-improving-the-harness-3-search-and-learning.md; review/improving-the-harness-3-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
