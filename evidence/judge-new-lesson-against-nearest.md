---
name: Judge a new lesson against its nearest stored lessons before saving
kind: technique
attached_to:
  - {to: memory-index-retrieve-read, as: technique}
---
Before storing a lesson, ask a judge in one request how it relates to the 6 lexically nearest in scope: a refined one is superseded, a contradicted one retired, and only a user-origin lesson may retire another.

## Sources
- sources/repos/qybaihe__mu.md: kyrn/docs/features/experience-library.md (unmeasured)

## History
- 2026-11-18 b151: created from the mu repo study
- 2026-11-18 f-b151: verifier b151 (log 20180): dedupe-memory-at-write hands the merge to the agent's own model instead of a separate one, and this source hands it to a separate judge model; technique moved to the parent memory-index-retrieve-read; statement unchanged
