---
name: "Unverified agent trajectories can still teach a fine-tuned model"
kind: finding
attached_to:
  - {to: finetune-on-agent-trajectories, as: evidence+}
---
For a coding agent's fine-tuning data, trajectories kept with no check taught about as well as ones kept only when a second rollout reproduced the patch (self-agreement, not tested correctness), at small scale. Scorers that grade may differ (inferred).

## Sources
- notes/items/gh-allenai-sera.md: SERA keeps teacher trajectories by patch agreement between two rollouts, with no tests run anywhere
- bound: notes/items/gh-allenai-sera.md: patch agreement used as a gate would reward copying the same edit and punish legitimate alternative fixes (inferred)

## History
- 2026-11-18 c: demoted from idea unverified-trajectories-still-teach: 'trajectories kept with no check taught about as well' is a measured result 'at small scale', not a design rule; it supports finetune-on-agent-trajectories' 'Fine-tuning a smaller model on agent trajectories... can raise its solve rate'.
