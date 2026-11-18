---
name: Sort each prompt line into skill, tool, lookup or delete
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Sort every prompt line: procedure to a skill, a hard limit into the tool, reference into a lookup, persona and older-model instructions deleted; give each rule moved into a tool one direct-call test.

## Sources
- notes/items/claude-com-resources-articles-building-agents-when-to-fold-subagents-into-your-m.md: the kit's fold step
- sources/repos/anthropics__single-agent-loop-kit.md: the support-desk example moves the returns policy into start_return, which refuses with an actionable message, and takes the customer id from the session; 03-fold.md proves a moved rule with a direct unit-test call

## History
- 2026-11-16 b43: created from the fold-subagents post and its kit
- 2026-11-17 b114: Sources line from the single-agent-loop-kit repo
