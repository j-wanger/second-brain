---
name: Judge a merge tool against the resolution that actually landed
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
Evaluate a merge tool by replaying recorded refused or conflicted merges and comparing its result with the resolution that actually landed.

## Sources
- notes/items/gh-ataraxy-labs-weave.md: weave stats --repo does this; the note recommends it for any future merge-tool trial

## History
- 2026-11-17 b82: created from the weave repo study
