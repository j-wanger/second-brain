---
name: Check review coverage against rows owed by a parse, not rows written
kind: technique
attached_to:
  - {to: required-set-from-pinned-source, as: technique}
---
Each code unit owes a review row per applicable question; agents get only the count of relevant sites, never line numbers, the gate recomputes sites from source, and producing agents get no shell, since shell derivation forged 100% coverage.

## Sources
- sources/repos/trailofbits__skills.md: plugins/c-review/README.md, AGENTS.md and scripts/check_ledger.py; the forged 100% was demonstrated end to end; the tool scope, not a prompt, is the control

## History
- 2026-11-18 b160: created from the trailofbits skills repo study
