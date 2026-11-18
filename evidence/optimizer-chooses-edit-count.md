---
name: Let the optimizer choose how many edits to apply, with no default shown
kind: technique
attached_to:
  - {to: regularize-search-moves, as: technique}
---
Ask the optimizer only how many of the proposed edits to apply this step, showing no default budget or history; clamp the answer to the number available and treat an unparseable reply as zero edits.

## Sources
- sources/repos/microsoft__SkillOpt.md: skillopt/optimizer/lr_autonomous.py and prompts/lr_autonomous.md (unmeasured)

## History
- 2026-11-18 b141: created from the SkillOpt repo study
