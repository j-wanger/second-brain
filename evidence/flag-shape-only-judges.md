---
name: Flag a judge made only of formatting checks
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Emit a mined task only when a concrete, checkable success criterion exists, make a rubric the primary grader, and flag judges made only of shape checks (sections present, length), since reformatting satisfies them without a better answer.

## Sources
- sources/repos/microsoft__SkillOpt.md: skillopt_sleep/llm_miner.py and judges.py; tasks that cannot be made checkable are dropped and logged (unmeasured)

## History
- 2026-11-18 b141: created from the SkillOpt repo study
- 2026-11-19 b169: moved from check-the-scoring-instrument to measure-checker-on-a-panel (consolidation): flags judges made only of shape checks, which wrong reformatted outputs pass: an under-checking checker
