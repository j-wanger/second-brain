---
name: Disable ambient context and pass each arm's elements explicitly
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Launch each variant with all ambient skills disabled and only that variant's skills passed by path, so no user or project skill enters any arm and the evaluated context is exact.

## Sources
- notes/items/gh-agentskills-agentskills.md: pi's no-skills flag plus repeatable skill paths; the note says a probe is needed to confirm skill folders from ancestor directories are also dropped
- notes/items/gh-benchflow-ai-skillsbench.md: skill exposure is a run-time switch, never baked into the image, with nudge levels off, name, description, full; prompts never name skills
- sources/repos/ControllableModel__SWE-Skills-Bench.md: a benchmark template config replaces the user's, only the bound skill is copied in, and .claude folders in the task repo are deleted
- sources/repos/JinyiHan99__Skill-Use-Bench.md: the runner image patches Claude Code so its bundled skills are not registered and cannot enter the trace of a single-skill measurement
- sources/repos/codeprakhar25__context-files-coding-agents.md: context files deleted in every arm, agent run bare

## History
- 2026-11-16 b10: created from the Agent Skills spec
- 2026-11-16 b31: Sources line from the SkillsBench repo; statement unchanged
- 2026-11-17 b91: Sources line added, from the SWE-Skills-Bench repository
- 2026-11-17 f-b96: Sources line from the Skill-Use-Bench repo (verifier b96, log 14093), moved from record-harness-version
- 2026-11-17 b119: Sources line from the context-files-coding-agents repo study; statement unchanged
