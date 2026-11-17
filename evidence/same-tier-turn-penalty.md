---
name: Halve the reward of a winner that took many more turns than its peers
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Within a rollout group, find the fewest turns among samples at the same reward tier, and halve the reward of any sample at that tier that used more than 8 turns beyond it, so over-exploration among winners earns less.

## Sources
- sources/repos/MSR-Orchard__execcritic.md: post_process_rewards.py, margin and factor set by environment variables; unmeasured

## History
- 2026-11-17 b98: created from the ExecCritic repo study
