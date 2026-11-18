---
name: Give the optimizer a description of the check, not the grader's output
kind: technique
attached_to:
  - {to: optimizer-prompts-omit-measurement, as: technique}
---
Feed the optimizer only a plain description of what a rule check wanted, and a fixed generic failure message for other judges; keep raw grader rationales in audit logs, so reflection cannot write a rule that imitates the check.

## Sources
- sources/repos/microsoft__SkillOpt.md: skillopt_sleep/replay.py and docs/sleep/README.md; fails closed to the generic message (unmeasured)

## History
- 2026-11-18 b141: created from the SkillOpt repo study
