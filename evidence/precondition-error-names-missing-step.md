---
name: A skill checks its preconditions and names the missing step
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Before running a skill, the executor checks its preconditions; if one is unmet it does not run and returns an error naming the step to take first, such as picking up the object.

## Sources
- sources/repos/ChenChiShui__selective-skill-invocation.md: selskill/envs/skill_manager.py

## History
- 2026-11-17 b90: created from the Skill or Skip repo
- 2026-11-17 f-b90: verifier b90 (log 13402): the claim that the paper's logged case shows an agent repeating the call removed from this Sources line; it comes from the paper note behind precondition-error-ignored, not this repo note
