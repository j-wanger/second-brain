---
name: Mutation-test an agent's instruction files
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Copy the agent setup with one text mutation each (delete or invert a rule, delete a section, blur a trigger, drop a skill, disable a hook); a mutant is killed when a claiming case regresses against a reference run.

## Sources
- notes/items/gh-jameskomo-config-drift-checker.md: tools/mutate.mjs; invert-rule swaps must/never/always/do not

## History
- 2026-11-16 b37: created from config-drift-checker
