---
name: Reading only the skill's contents page hurt one task
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: mixed}
---
On one task, an agent that read the skill's linked reference scored 1.0 against 0.10 without skills; another read only the skill tables of contents and scored 0.45 against 0.85 without. One trial per arm.

## Sources
- sources/repos/benchflow-ai__skillsbench.md: task-review audit-skillsbench.md, PR 755; n=1 per arm, the authors ask for 3 or more trials

## History
- 2026-11-17 b116: created from the SkillsBench repo note
- 2026-11-17 f-b116: also attached as evidence- to small-always-loaded-layer (verifier b116: the run that stopped at the stub scored 0.45 against 0.85 without skills)
- 2026-11-18 x: attached both for and against keep-loaded-context-small; now one mixed attachment (owner ruling: mixed type)
