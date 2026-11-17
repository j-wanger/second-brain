---
name: A changed file missing from the reviewer's reviewed paths parks the run
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Require the reviewer to return the paths it reviewed; a changed file missing from that list counts as unreviewed and parks the run, so silence never counts as clean.

## Sources
- notes/items/gh-kunchenguid-no-mistakes.md: no-mistakes reviewed_paths coverage record

## History
- 2026-11-16 b62: created, from the no-mistakes repo
