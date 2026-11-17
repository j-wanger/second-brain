---
name: Predict an unseen task's difficulty from features fitted to frozen IRT
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
Fit plain item response theory first, freeze the task difficulties, then fit ridge regression from task features (text embeddings or rubric scores from a model judge) to difficulty; two-stage fitting beat joint training.

## Sources
- notes/items/arxiv-org-abs-2604-00594.md: paper 3.2.1 and Appendix C.4; needs hundreds of tasks with response data

## History
- 2026-11-17 b76: created from the agentic-benchmark IRT paper
