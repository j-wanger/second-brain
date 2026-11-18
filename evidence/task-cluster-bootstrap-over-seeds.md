---
name: With repeated seeds, average per task and resample whole tasks
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Pair outcomes by task id: with one run, McNemar on binary success plus a percentile-bootstrap interval on the delta; with repeated seeds, average per task, resample whole tasks and omit McNemar rather than treating seeds as independent.

## Sources
- sources/repos/microsoft__SkillOpt.md: docs/sleep/evalkit.md (unmeasured)

## History
- 2026-11-18 b141: created from the SkillOpt repo study
