---
name: Merge reflection patches level by level, failures first
kind: technique
attached_to:
  - {to: verbal-reflection-on-failure, as: technique}
---
Merge per-minibatch edit patches level by level, failure and success groups apart, then combine with failure edits first; keep edits that recur across patches, drop one-patch edits that look task-specific, and fall back to concatenation.

## Sources
- sources/repos/microsoft__SkillOpt.md: skillopt/gradient/aggregate.py and prompts/merge_failure.md, which track a support count per edit (unmeasured)

## History
- 2026-11-18 b141: created from the SkillOpt repo study; reflect-failures-and-successes-apart holds the split reflection, this the merge
