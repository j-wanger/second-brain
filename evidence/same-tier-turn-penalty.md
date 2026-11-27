---
name: "One trainer halves the reward of a winner that took many more turns than its peers"
kind: technique
attached_to:
  - {to: cost-penalty-within-reward-tier, as: technique}
---
One trainer finds the fewest turns among same-tier samples in a rollout group and halves the reward of any at that tier using more than 8 turns beyond it, so longer runs receive less reward (unmeasured).

## Sources
- sources/repos/MSR-Orchard__execcritic.md: post_process_rewards.py, margin and factor set by environment variables; unmeasured

## History
- 2026-11-17 b98: created from the ExecCritic repo study
- 2026-11-17 f-b98: verifier b98 (log 14275): moved from cost-beside-accuracy, which it does not carry out, to the new idea cost-penalty-within-reward-tier
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/6 (sources/owner/2026-11-27-walkthrough-improving-the-harness-6-objectives-and-signals.md; review/improving-the-harness-6-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
