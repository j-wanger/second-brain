---
name: Check shell changes after the fact against a snapshot
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
A shell command cannot be asked about first: store every file differing from HEAD before it runs, find every file it changed after, check each like an edit, and tell the agent to undo or ask the user.

## Sources
- sources/repos/clirimajeti__codemyrules.md: the pre-edit guard asks the user before suppression, lint-config and protected-path edits; shell calls get this after-check (unmeasured)

## History
- 2026-11-17 b119: created from the codemyrules repo study
