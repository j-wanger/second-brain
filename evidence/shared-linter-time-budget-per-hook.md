---
name: One time budget shared by all linters of a hook
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Give each check hook one time budget shared by all its linters (10 seconds after an edit, 60 at turn end), so they cannot add up past the hook's timeout; a linter starting late is skipped with a note.

## Sources
- sources/repos/clirimajeti__codemyrules.md: skills/codemyrules/scripts/core/lib.mjs and the feedback-loop reference (unmeasured)

## History
- 2026-11-17 f-b119: created from a miss found by verifier b119 (codemyrules: the shared per-hook time budget was dropped; only its fail-open side was logged)
