---
name: Each agent write command does one named action
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Give each agent-facing write command one named action on the narrowest stable resource ID, offer a dry-run or draft first where the service allows, and never hide writes inside broad commands such as fix, debug or auto.

## Sources
- sources/repos/openai__skills.md: cli-creator SKILL.md (unmeasured)

## History
- 2026-11-18 b147: created from the OpenAI skills catalog repo study
