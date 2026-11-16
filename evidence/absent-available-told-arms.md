---
name: Three exposure arms with an opened-at-step log
aliases: [absent, available, told]
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
Run three arms: the item absent, available but unmentioned, and the agent told to use it. Log from each trajectory whether and at which step it was opened, so a null splits into never read and read but unhelpful.

## Sources
- notes/items/arxiv-org-abs-2605-23657.md: OpenSkillEval's no-skill, no-force and force-using arms, with read rate checked from trajectories
- notes/items/arxiv-org-abs-2606-11543.md: SkillJuror runs no skill, flat file and on-demand layout, logging per trial which skill resources were touched and in which third of the run

## History
- 2026-11-16 b8: created from OpenSkillEval
- 2026-11-16 b17: Sources line from SkillJuror; statement unchanged
