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

## History
- 2026-11-16 b8: created from OpenSkillEval
- 2026-11-16 b17: Sources line from SkillJuror; statement unchanged
- 2026-11-16 f-b17: SkillJuror Sources line removed (verifier b17: its no-skill, flat and on-demand arms compare layouts and have no told-to-use arm); moved to separate-retrieval-from-use as an Implementations line
