---
name: Put each fact on the lowest level that reaches the agent in time
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Place each fact on the lowest level that still reaches the agent in time: the skill description (every session), the skill body (on use), references (on a named case), tool help, then tool replies, errors and checkers.

## Sources
- notes/items/gh-nicobailon-skill-diet.md: skills/skill-diet/SKILL.md; unmeasured
- sources/repos/eous__turnstone-memory.md: a fact only some sessions need, such as the working directory, goes in the descriptions of the tools that use it, not the system prompt, so it follows the tool set

## History
- 2026-11-16 b37: created from skill-diet
- 2026-11-17 b123: Sources line from the turnstone-memory repo study
- 2026-11-18 b144: Sources line from the skill-diet repo
- 2026-11-18 f-b144: nicobailon__skill-diet line removed (verifier b144, log 19449): the b37 skill-diet note line already cites skills/skill-diet/SKILL.md; a paper and its own repo, or a second study of one repository, is not a second source
