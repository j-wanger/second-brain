---
name: Prompting for fewer skill calls cut calls but not harm
kind: finding
attached_to:
  - {to: restraint-needs-a-missing-permission, as: mixed}
---
A 'call only when necessary' prompt cut skill calls to 1.41 per episode but scored 71.9%, below no skills; an explicit skip skill was never called, and calls stayed at 2.34.

## Sources
- notes/items/arxiv-org-abs-2606-00510.md: Table 9, Qwen3-8B on ALFWorld; frontier models may differ (unverified)
- sources/repos/ChenChiShui__selective-skill-invocation.md: the repo's engineering-baselines README, 128 ALFWorld episodes; an in-context oracle also scored 71.9%, against 86.7% for the trained model

## History
- 2026-11-16 b30: created from Skill or Skip
- 2026-11-16 f-b30: also attached as evidence- on restraint-needs-a-missing-permission (verifier b30, log 3825): the prompt did cut skill calls, so text moved restraint some; evidence+ kept for the ignored skip skill
- 2026-11-17 b90: Sources line from the Skill or Skip repo
- 2026-11-18 x: attached both for and against restraint-needs-a-missing-permission; now one mixed attachment (owner ruling: mixed type)
