---
name: Inject the file skeleton before an edit and errors after it
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Before an edit, inject the file's skeleton (at most 8 imports, 10 classes, 12 functions); after it, inject type and lint errors, at most 5 plus a count of the rest, and say nothing when clean.

## Sources
- sources/repos/parcadei__Continuous-Claude-v3.md: edit-context-inject.ts and post-edit-diagnostics.ts (unmeasured)

## History
- 2026-11-18 b148: created from the Continuous-Claude-v3 repo study
