---
name: Fine-tuned agents plus a trained verifier reached 32% and 26%
kind: finding
attached_to:
  - {to: finetune-on-agent-trajectories, as: evidence+}
---
Fine-tuned agents with verifiers trained on agent trajectories, picking best-of-n, reached 32% on SWE-Bench Verified and 26% on Lite. The authors say ablations show compute, not dataset size, now limits gains.

## Sources
- sources/repos/SWE-Gym__SWE-Gym.md: README; the ablations are not in the repo files read; 2.4K tasks from 11 Python repos

## History
- 2026-11-17 b104: created from the SWE-Gym repo study
