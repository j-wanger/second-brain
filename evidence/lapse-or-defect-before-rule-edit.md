---
name: Ask whether an existing rule would have prevented the failure before editing rules
kind: technique
attached_to:
  - {to: reflect-only-on-fixable-failures, as: technique}
---
Before editing a skill from a failure, ask whether a rule in it, if followed, prevents the failure. If so, it is an execution lapse: add a reminder, keep the rule. If unsure, choose lapse.

## Sources
- sources/repos/microsoft__SkillOpt.md: skillopt/optimizer/skill_aware.py; reminders go to a protected appendix that ordinary edits cannot touch (unmeasured)

## History
- 2026-11-18 b141: created from the SkillOpt repo study
