---
name: Carry each change as a delta against current specs
kind: technique
attached_to:
  - {to: agree-done-before-work, as: technique}
---
Keep current specs and in-flight changes apart: each change carries only a delta (added, modified, removed, renamed requirements) against the current specs, folded into them when the change is archived.

## Sources
- notes/items/gh-fission-ai-openspec.md: OpenSpec's specs/ and changes/ trees; archive.ts checks tasks, merges deltas, moves the change folder (unmeasured)

## History
- 2026-11-16 b57: created from OpenSpec
