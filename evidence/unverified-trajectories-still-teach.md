---
name: "Unchecked trajectories trained similarly at small scale (not equivalence)"
kind: finding
attached_to:
  - {to: finetune-on-agent-trajectories, as: evidence+}
---
For a coding agent's fine-tuning data, models trained on unchecked trajectories scored similarly to those trained on ones a second rollout reproduced (self-agreement, not tested correctness), at small scale. This does not establish equivalence or replace independent acceptance evidence.

## Sources
- notes/items/gh-allenai-sera.md: SERA keeps teacher trajectories by patch agreement between two rollouts, with no tests run anywhere
- bound: notes/items/gh-allenai-sera.md: patch agreement used as a gate would reward copying the same edit and punish legitimate alternative fixes (inferred)

## History
- 2026-11-18 c: demoted from idea unverified-trajectories-still-teach: 'trajectories kept with no check taught about as well' is a measured result 'at small scale', not a design rule; it supports finetune-on-agent-trajectories' 'Fine-tuning a smaller model on agent trajectories... can raise its solve rate'.
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/2 (sources/owner/2026-11-27-walkthrough-improving-the-harness-2-scaffold-and-model.md; review/improving-the-harness-2-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
