---
name: Tell a schema-less workflow child its final message is the value a script reads
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
The text route, for a workflow child with no output schema: tell it its final message is the value a script passes to the next stage, read by no person, so it returns bare data, not a padded report.

## Sources
- sources/repos/tintinweb__pi-subagents.md: src/prompts.ts (unmeasured)

## History
- 2026-11-18 b160: created from the pi-subagents repo study
- 2026-11-19 f-owner: lens recheck 2026-11-19 (exp-verifier-lenses-fresh, log 21267): moved from keep-loaded-context-small to answers-code-reads-go-through-typed-tools as a technique of the text route that idea marks as the case to avoid (its tintinweb line, verifier f-b15); statement scoped to children with no output schema, so the store no longer endorses what it files as avoid without a link
