---
name: Tag each training trajectory with its harness-graded outcome
kind: technique
attached_to:
  - {to: finetune-on-agent-trajectories, as: technique}
---
Evaluate each expert trajectory in the task harness and write it to the fine-tuning set with a resolved flag from the eval report, rather than dropping unresolved ones.

## Sources
- sources/repos/SWE-bench__SWE-smith.md: train/traj_mgr/collect_trajs.py; the guide trains on the resolved ones (unmeasured)

## History
- 2026-11-17 b104: created from the SWE-smith repo study
