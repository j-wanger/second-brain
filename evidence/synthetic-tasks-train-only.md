---
name: Synthetic and recalled tasks only enlarge train; overlapping validation cannot certify
kind: technique
attached_to:
  - {to: holdout-matches-the-claim, as: technique}
---
Draw validation and test only from real tasks, by stable hash; synthetic rephrasings and recalled history only enlarge train and never re-enter with held-out ids. A gate whose validation overlaps what reflection saw stages edits but never certifies them.

## Sources
- sources/repos/microsoft__SkillOpt.md: skillopt_sleep/mine.py, dream.py and consolidate.py (unmeasured)

## History
- 2026-11-18 b141: created from the SkillOpt repo study
