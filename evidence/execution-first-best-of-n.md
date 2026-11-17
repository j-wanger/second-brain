---
name: "Choose among patches by execution first, a judge only to prune and break ties"
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
To pick among N candidate patches, keep the top half by an execution-free judge, then those with the most regression passes, then the best score on agent-written reproduction tests; the judge only prunes and breaks ties.

## Sources
- notes/items/gh-r2e-gym-r2e-gym.md: hybrid verifier in one repo; the README claims 51% on SWE-Bench Verified with it (paper not read, unverified)
- sources/repos/R2E-Gym__R2E-Gym.md: create_bestofn_aggregate.py, the same four-stage filter

## History
- 2026-11-16 b14: created from R2E-Gym
- 2026-11-17 b103: Sources line from the R2E-Gym repo study
