---
name: Hand a subagent its task through a file, not the orchestrator's context
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
A script copies one task's full text from the plan into a file the implementer reads in one call, so the task text never passes through the orchestrator's context; each fresh subagent gets only the context built for it.

## Sources
- sources/repos/obra__superpowers.md: skills/subagent-driven-development/scripts/task-brief and SKILL.md (unmeasured)

## History
- 2026-11-18 b145: created from the superpowers repo study
