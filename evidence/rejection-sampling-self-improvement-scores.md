---
name: Rejection-sampling fine-tuning on own runs reached 20% and 10%
kind: finding
attached_to:
  - {to: finetune-on-agent-trajectories, as: evidence+}
---
Rejection-sampling fine-tuning on a model's own runs, in a second scaffold, brought a 32B model to 20% and a 7B model to 10% on SWE-Bench Lite. No before-tuning score is given beside them.

## Sources
- sources/repos/SWE-Gym__SWE-Gym.md: README, MoatlessTools scaffold; no limits stated

## History
- 2026-11-17 b104: created from the SWE-Gym repo study
