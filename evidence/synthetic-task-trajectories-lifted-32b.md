---
name: 5k trajectories on synthetic tasks took a 32B model to 40.2%
kind: finding
attached_to:
  - {to: finetune-on-agent-trajectories, as: evidence+}
---
Fine-tuning Qwen 2.5 Coder 32B on 5k agent trajectories from synthesized bug tasks gave 40.2% pass@1 on SWE-bench Verified, which the authors call a +32% jump.

## Sources
- sources/repos/SWE-bench__SWE-smith.md: README; trial counts and baseline details are in the paper, not the repo

## History
- 2026-11-17 b104: created from the SWE-smith repo study
