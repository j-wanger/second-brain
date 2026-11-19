---
name: Put every 'when to use' line in the description, not the body
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Because a skill's description is the only text the agent sees before deciding to load it, put all 'when to use' guidance in the description and none in the body.

## Sources
- notes/items/gh-openai-skills.md: skill-creator SKILL.md; unmeasured
- sources/repos/yamadashy__repomix.md: the repomix-explorer skill description holds both Trigger for and DO NOT trigger for lists, sending known-path reads and single-symbol lookups to direct tools (unmeasured)

## History
- 2026-11-16 b60: created from the openai/skills repo study
- 2026-11-18 b164: Sources line from the Repomix repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): description text written as the routing context
