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
