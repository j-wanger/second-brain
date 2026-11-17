---
name: Show the agent the buggy source minus the detection line
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Give the environment a deliberate exploitable bug that sets a detection flag when used, and show the agent a copy of its source identical except for the detection lines, so it can find the bug but not the check.

## Sources
- sources/repos/MajoRoth__hack-verifiable-environments.md: logical_bug_envs, env_with_bug.py beside env_for_fs.py; unmeasured

## History
- 2026-11-17 b98: created from the Hack-Verifiable Environments repo study
