---
name: "Where grader details are protected, give the optimizer a description of the check"
kind: technique
attached_to:
  - {to: optimizer-prompts-omit-measurement, as: technique}
---
Where grader details must stay protected, one design feeds the optimizer a plain description of what a rule check wanted and a fixed generic message for other judges, keeping raw rationales in audit logs; it may lose useful diagnosis.

## Sources
- sources/repos/microsoft__SkillOpt.md: skillopt_sleep/replay.py and docs/sleep/README.md; fails closed to the generic message (unmeasured)

## History
- 2026-11-18 b141: created from the SkillOpt repo study
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/4 (sources/owner/2026-11-27-walkthrough-improving-the-harness-4-proposer-context.md; review/improving-the-harness-4-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
