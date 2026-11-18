---
name: Measure an aid by paired runs with and without it, unnamed
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Measure a context aid with paired runs: same task, container and model, with and without the aid mounted, the instruction never naming it, three trials per cell, and deltas taken per task.

## Sources
- notes/items/arxiv-org-abs-2602-12670.md: SkillsBench arms A and B; score is task-macro pass rate plus normalized gain
- sources/repos/anthropics__skills.md: skill-creator spawns a with-skill and a without-skill subagent per case in the same turn; aggregate_benchmark.py reports pass-rate, time and token deltas
- sources/repos/anthropics__single-agent-loop-kit.md: an environment switch hides chosen skills without code changes; the domain's tasks are rerun without the skill, same reps, and an unchanged score means the model does not need it (unmeasured)

## History
- 2026-11-16 b29: created from SkillsBench
- 2026-11-17 b114: Sources line from the anthropics/skills repo study
- 2026-11-17 f-b114: Sources line from the single-agent-loop-kit repo study, in place of the dropped skill-off-switch-ablation (verifier b114, log 16041)
