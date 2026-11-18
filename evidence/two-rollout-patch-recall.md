---
name: Soft-verify a task by line recall between two independent rollouts
kind: technique
attached_to:
  - {to: unverified-trajectories-still-teach, as: technique}
---
One rollout writes a patch and PR description; a fresh rollout works from that description on the clean repo. Keep the task if enough changed lines of the first patch appear verbatim in the second. No tests run.

## Sources
- notes/items/gh-allenai-sera.md: sera/datagen/data/eval/eval.py compare_patch_recall
- notes/items/arxiv-org-abs-2601-20789.md: paper Section 3.1; the second rollout sees only the synthetic PR description; specialization configs use threshold 0.5
- sources/repos/allenai__SERA.md: rollout one's fix steps rewritten into a synthetic PR that rollout two solves; eval.py keeps it at a recall threshold (1 hard, 0 none)

## History
- 2026-11-17 b75: created from SERA
- 2026-11-17 b75: Sources line from the SERA paper
- 2026-11-17 b112: Sources line from the SERA repo study
