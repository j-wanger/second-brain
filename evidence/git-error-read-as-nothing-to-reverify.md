---
name: An agent tool that turned any git error into an empty change list told agents nothing needed checking
kind: finding
attached_to:
  - {to: no-silent-failure, as: evidence+}
---
Agent-facing tools returned an empty changed-file list on any git error, so a mistyped ref, a shallow clone or a daemon outside the repository each produced a confident nothing to re-verify; the tools now report the failure.

## Sources
- sources/repos/reticlehq__reticle.md: CHANGELOG; cases named, no counts; the CI gate keeps degrading to no changes, by stated choice, since there a pass is not an answer an agent acts on (the case to avoid)

## History
- 2026-11-23 b180: created from the Reticle repo study (removal lens, note item 51)
