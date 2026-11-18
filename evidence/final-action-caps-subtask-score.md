---
name: Cap a subtask's score by its final write action
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
When a subtask made a write action, have the judge score the last resolved action separately and take the minimum of trajectory and action scores, so a good conversation cannot hide a wrong final action.

## Sources
- sources/repos/meituan-longcat__vitabench-2.0.md: personalization_orchestrator.py, used when outcome reward is on; subtasks without writes keep the trajectory score (unmeasured)

## History
- 2026-11-18 b140: created from the VitaBench 2.0 repo study
