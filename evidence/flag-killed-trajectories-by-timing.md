---
name: Flag trajectories another process killed, from timing
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Flag a trajectory as killed when it has no finish action and its last step falls within -5 s to +90 s of another run's end, or of a cluster of 3+ unfinished trajectories from 2+ runs within 15 s.

## Sources
- sources/repos/ElliotXinqiWang__PBTbench.md: paper/analysis/flag_killed_trajectories.py; read, not run

## History
- 2026-11-17 b92: created from the PBT-Bench repo study
