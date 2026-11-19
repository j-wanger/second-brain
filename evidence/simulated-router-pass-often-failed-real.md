---
name: Descriptions passing a simulated router often failed real routing
kind: finding
attached_to:
  - {to: shrink-description-under-router-check, as: evidence+}
---
Of 600 skill descriptions compressed under a simulated routing oracle, only 252 (42.0%) passed real agent routing directly; 245 (40.8%) needed clauses restored and 39 (6.5%) fell back to the original.

## Sources
- sources/repos/zealgoswami-lab__skillreducer.md: SkillReducer paper results restated in docs; the repo's real-routing phase is marked planned, so not reproduced here

## History
- 2026-11-18 b165: created from the skillreducer reimplementation repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to shrink-description-under-router-check (consolidation): supports that technique's real-check step
