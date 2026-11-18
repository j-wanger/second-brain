---
name: Judge a new lesson against its nearest stored lessons before saving
kind: technique
attached_to:
  - {to: dedupe-memory-at-write, as: technique}
---
Before storing a lesson, ask a judge in one request how it relates to the 6 lexically nearest in scope: a refined one is superseded, a contradicted one retired, and only a user-origin lesson may retire another.

## Sources
- sources/repos/qybaihe__mu.md: kyrn/docs/features/experience-library.md (unmeasured)

## History
- 2026-11-18 b151: created from the mu repo study
