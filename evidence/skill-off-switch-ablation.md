---
name: An environment switch hides a skill to test whether it does anything
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
List only skill names and descriptions, return a body through a load_skill tool, and let an environment switch hide chosen skills without code changes; rerun the domain's tasks with the skill removed and tools kept, same reps.

## Sources
- sources/repos/anthropics__single-agent-loop-kit.md: reference_loop/loop.py KIT_SKILLS_OFF; 03-fold.md: if the score is the same without the skill, the model does not need it (unmeasured)

## History
- 2026-11-17 b114: created from the single-agent-loop-kit repo study
