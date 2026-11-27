---
name: "Keep a task on patch-line recall in a fresh second rollout (not a correctness check)"
kind: technique
attached_to:
  - {to: finetune-on-agent-trajectories, as: technique}
---
One rollout writes a patch and PR description; a fresh rollout works from that description on the clean repo, and the task is kept if enough first-patch lines recur verbatim. No tests run, so agreement is not correctness.

## Sources
- notes/items/gh-allenai-sera.md: sera/datagen/data/eval/eval.py compare_patch_recall
- notes/items/arxiv-org-abs-2601-20789.md: paper Section 3.1; the second rollout sees only the synthetic PR description; specialization configs use threshold 0.5
- sources/repos/allenai__SERA.md: rollout one's fix steps rewritten into a synthetic PR that rollout two solves; eval.py keeps it at a recall threshold (1 hard, 0 none)

## History
- 2026-11-17 b75: created from SERA
- 2026-11-17 b75: Sources line from the SERA paper
- 2026-11-17 b112: Sources line from the SERA repo study
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/2 (sources/owner/2026-11-27-walkthrough-improving-the-harness-2-scaffold-and-model.md; review/improving-the-harness-2-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
