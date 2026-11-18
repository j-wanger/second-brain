---
name: Warn on a pass claim after a gate errored or printed nothing
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Scan recent transcripts: when a gate command errored or printed nothing and a pass claim follows within 12 events, warn; words such as unverified or crashed suppress the warning.

## Sources
- notes/items/gh-yawlabs-ctxlint.md: checks/session/unverified-gate-claimed-clean.ts; the note suggests comparing claims with recorded exit codes instead of a transcript regex

## History
- 2026-11-16 b39: created from ctxlint
- 2026-11-17 b108: Sources line from the ctxlint repo study
- 2026-11-17 f-b108: ctxlint repo-study Sources line removed (verifier b108, log 15464): the gh-yawlabs-ctxlint line already cites the same check of the same repository
