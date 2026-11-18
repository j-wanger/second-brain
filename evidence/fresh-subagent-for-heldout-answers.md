---
name: Answer held-out prompts in a fresh subagent, not the session that saw them
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
When an optimizer's model work runs in the user's own agent session, answer each prompt in a fresh subagent whose whole input is the prompt text, since the session has seen the held-out tasks and their references.

## Sources
- sources/repos/microsoft__SkillOpt.md: plugins/claude-code/commands/skillopt-sleep-handoff.md (unmeasured)

## History
- 2026-11-18 b141: created from the SkillOpt repo study
