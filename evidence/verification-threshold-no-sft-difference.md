---
name: "No significant difference detected across patch-agreement filter thresholds, at limited scale"
kind: finding
attached_to:
  - {to: finetune-on-agent-trajectories, as: evidence+}
---
Training on data filtered at patch-recall thresholds 0, 0.25, 0.75 and 1 showed no significant difference (Kruskal-Wallis p = .066, up to 7,400 samples); this non-detection at limited scale does not establish equivalence.

## Sources
- notes/items/gh-allenai-sera.md: SERA paper section 5.1, figure 5; authors warn it may not hold for larger models or more data; even the strictest threshold is agent self-agreement, not correctness
- notes/items/arxiv-org-abs-2601-20789.md: paper Section 5; not about grading
- conflicts with: filtered-training-tasks-raised-resolve

## History
- 2026-11-17 b75: created from SERA
- 2026-11-17 b75: Sources line from the SERA paper
- 2026-11-17 f-b75: conflicts line to filtered-training-tasks-raised-resolve (verifier b75, log 11583)
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/2 (sources/owner/2026-11-27-walkthrough-improving-the-harness-2-scaffold-and-model.md; review/improving-the-harness-2-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
