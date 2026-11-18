---
name: Refuse to commit a model-written edit made against a stale copy
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Before committing a model-written entry onto a branch, check whether the target file changed upstream since the copy the model wrote against; if it did, refuse, since the entry would make the change unmergeable.

## Sources
- sources/repos/giampaolo__psutil.md: .github/workflows/changelog_bot.py; unmeasured
- sources/repos/microsoft__SkillOpt.md: docs/sleep/multi-skill-staging.md pins proposal and live bytes by SHA-256 and refuses to publish if the live file or its real path changed after the baseline read; a journal with backups allows rollback (unmeasured)

## History
- 2026-11-17 b127: created from the psutil repo study
- 2026-11-18 b141: Sources line from the SkillOpt repo study
