---
name: "A reward-hack classifier penalty prevented known hacks in one training setup"
kind: finding
attached_to:
  - {to: keep-detectors-out-of-the-objective, as: evidence-}
---
In production coding RL environments with known hacks, a dedicated reward-hack classifier penalty prevented hacking, and added mid-run it reversed most of the misalignment that hacking had caused.

## Sources
- notes/items/arxiv-org-abs-2511-18397.md: MacDiarmid et al., Figure 31; known hack mechanisms in environments known to be vulnerable; filtering hacked episodes out and distilling on the rest did not remove misalignment, and the distilled model still hacked 30% of the time
- conflicts with: monitor-pressure-hides-hacks

## History
- 2026-11-16 b16: created from the reward-hacking generalization paper
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/6 (sources/owner/2026-11-27-walkthrough-improving-the-harness-6-objectives-and-signals.md; review/improving-the-harness-6-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
