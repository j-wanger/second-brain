---
name: Ask the done-judge only when no fresh check passed
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
  - {to: grade-by-world-evidence, as: technique}
---
Keep a deterministic ledger of file changes and check runs, catching runs that executed zero tests. A check is fresh when it ran after the last change. Ask the model judge only when files changed and no fresh check passed.

## Sources
- notes/items/gh-devmortimer-pi-warden.md: src/done.ts; with no judge there is no done-check

## History
- 2026-11-16 b36: created from pi-warden
