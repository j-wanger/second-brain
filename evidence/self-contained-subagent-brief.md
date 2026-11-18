---
name: "Each subagent brief carries its own paths, constraints and report format"
kind: technique
attached_to:
  - {to: fan-out-only-for-separable-work, as: technique}
---
Subagents see none of the coordinator's conversation, so each delegated task carries the paths, constraints and report format it needs.

## Sources
- sources/repos/anthropics__skills.md: managed-agents-multiagent.md (unmeasured)
- sources/repos/disler__claude-code-hooks-mastery.md: a sub-agent starts with no conversation history and answers the parent's prompt, so that prompt must carry what it needs; the description field decides when it is used
- sources/repos/javierbrea__eslint-plugin-boundaries.md: repo study: a coordinator subagent with no Write or Edit tools, allowed to spawn only named subagents, briefs a cheaper coder that shares none of its context with files, symbols, interfaces and the placement decision

## History
- 2026-11-17 b114: created from the anthropics/skills repo study
- 2026-11-17 b122: Sources line from the hooks-mastery repo note
- 2026-11-17 b133: Sources line from the eslint-plugin-boundaries repo study; statement unchanged
