---
name: Flag repeated identical commands in session transcripts
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Read session transcripts and flag three or more identical commands in a row, or short repeated cycles, by plain comparison of the command text, with no model call.

## Sources
- notes/items/gh-yawlabs-ctxlint.md: checks/session/loop-detection.ts; compares commands only, not their results

## History
- 2026-11-16 f-b39: created from ctxlint (verifier b39, log 5412), moved from a Sources line on mechanical-repeat-detection; deterministic-baseline-first had no room for a line
