---
name: Tell a workflow child its final message is the value a script reads
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Tell each workflow child that its final message is the value a script passes to the next stage, read by no person, so it returns bare data, not a report whose padding becomes the next stage's input.

## Sources
- sources/repos/tintinweb__pi-subagents.md: src/prompts.ts (unmeasured)

## History
- 2026-11-18 b160: created from the pi-subagents repo study
