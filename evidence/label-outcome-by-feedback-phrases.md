---
name: Mine tasks from sessions, labelled by the user's later feedback phrases
kind: technique
attached_to:
  - {to: self-correction-needs-external-signal, as: technique}
---
Take a session's first substantive prompt as the task, keep later prompts as follow-up constraints, and label the outcome from approval or complaint phrases: complaint with no later approval fails, approval succeeds, unresolved re-asks are mixed.

## Sources
- sources/repos/microsoft__SkillOpt.md: skillopt_sleep/mine.py and harvest.py, an English phrase list with no model call (unmeasured)

## History
- 2026-11-18 b141: created from the SkillOpt repo study
