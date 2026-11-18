---
name: A changed file missing from the reviewer's reviewed paths parks the run
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Require the reviewer to return the paths it reviewed; a changed file missing from that list counts as unreviewed and parks the run, so silence never counts as clean.

## Sources
- notes/items/gh-kunchenguid-no-mistakes.md: no-mistakes reviewed_paths coverage record
- sources/repos/kunchenguid__no-mistakes.md: review.go; an omitted file gets at most one focused pass over only the missing files before the run parks for approval (unmeasured)

## History
- 2026-11-16 b62: created, from the no-mistakes repo
- 2026-11-18 b136: Sources line added from the no-mistakes repo study
