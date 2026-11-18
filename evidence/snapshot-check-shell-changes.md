---
name: Check shell changes after the fact against a snapshot
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
A shell command cannot be asked about first: store every file differing from HEAD before it runs, find every file it changed after, check each like an edit, and tell the agent to undo or ask the user.

## Sources
- sources/repos/clirimajeti__codemyrules.md: the pre-edit guard asks the user before suppression, lint-config and protected-path edits; shell calls get this after-check (unmeasured)

## History
- 2026-11-17 b119: created from the codemyrules repo study
- 2026-11-17 f-b119: verifier b119 (log 16662): moved from guard-the-boundary-out-of-reach (whose check runs before the action) to flag-unrequested-changes (finding the files a command actually changed); the pre-edit ask part is guard-check-config-edits
- 2026-11-17 f-fix-b123: moved from flag-unrequested-changes to enforce-advice-at-action-points beside lint-changed-lines-only (verifier fix-b123, log 17508): it applies the per-edit rule checks to every file a shell call changed, not a grade of changes outside the task's files
