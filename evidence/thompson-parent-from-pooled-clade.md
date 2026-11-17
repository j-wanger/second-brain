---
name: Thompson-sample the parent from its lineage's pooled pass counts
kind: technique
attached_to:
  - {to: weight-parents-by-descendants, as: technique}
---
Pool every 0/1 task result of a node and all its descendants, and pick the parent to expand by Thompson sampling over Beta(1+successes, 1+failures) of the pooled counts. Pooling weights a lineage by its evaluation volume.

## Sources
- notes/items/arxiv-org-abs-2510-21614.md: HGM hgm.py expand and tree.py get_decendant_evals
- notes/items/gh-metauto-ai-hgm.md: HGM repo: one clade estimate from all 0/1 outcomes of a node and its descendants, so a parent with mediocre own results but strong children ranks high
- bound: notes/items/gh-metauto-ai-hgm.md: the reference estimator likely extends the parent's own outcome list in place, inflating its counts and corrupting its mean; the paper's numbers may come from another revision (inferred from reading the code, not run; the paper note says the same)
- sources/repos/RealLcz__MGM.md: hgm.py TS_sample over descendant evals, inherited from HGM; expansion still waits for evaluations to the alpha power to reach the tree size

## History
- 2026-11-16 b62: created, from the Huxley-Godel Machine paper and code
- 2026-11-16 f-b62: bound added for the likely in-place-extend defect both HGM notes state (verifier b62, missed); statement unchanged
- 2026-11-17 b103: Sources line from the MGM repo study
