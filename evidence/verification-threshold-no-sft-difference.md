---
name: Fine-tuning data filtered at any patch-agreement threshold trained equally well
kind: finding
attached_to:
  - {to: unverified-trajectories-still-teach, as: evidence+}
---
Training on data filtered at patch-recall thresholds 0, 0.25, 0.75 and 1 gave no significant difference (Kruskal-Wallis p = .066, up to 7,400 samples); unverified first-rollout trajectories did about as well.

## Sources
- notes/items/gh-allenai-sera.md: SERA paper section 5.1, figure 5; authors warn it may not hold for larger models or more data; even the strictest threshold is agent self-agreement, not correctness
- notes/items/arxiv-org-abs-2601-20789.md: paper Section 5; not about grading
- conflicts with: filtered-training-tasks-raised-resolve

## History
- 2026-11-17 b75: created from SERA
- 2026-11-17 b75: Sources line from the SERA paper
- 2026-11-17 f-b75: conflicts line to filtered-training-tasks-raised-resolve (verifier b75, log 11583)
