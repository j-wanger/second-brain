---
name: Unrelated noise skills barely moved a trained invoker
kind: finding
attached_to:
  - {to: memory-timing-schedule, as: evidence+}
---
A model trained to call or skip skills scored 24.2% with 18 skills, 25.4% with 38 and 21.4% with 68, calling a noise skill at most 5 of 250 times (2.0%).

## Sources
- sources/repos/ChenChiShui__selective-skill-invocation.md: robustness README, one checkpoint on BFCL; noise skills from unrelated domains, so near-miss distractors are untested

## History
- 2026-11-17 b90: created from the Skill or Skip repo
