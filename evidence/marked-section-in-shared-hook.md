---
name: Install into a shared hook as a marked section
status: dropped
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Append a tool's hook code to a shared hook file as a section between start and end markers, beside other tools' code; removal cuts only that section and deletes the file when only a shebang remains.

## Sources
- notes/items/gh-re-cinq-shift-log.md: internal/git/hooks.go, about 60 lines; unmeasured

## History
- 2026-11-16 b47: created from the shift-log study
- 2026-11-16 f-fix-b51: dropped (verifier fix-b51, missed items; verifier b47, log 6944): it does not carry out guard-the-boundary-out-of-reach, and f-b46 dropped its sibling installer-never-replaces-foreign-hook as out of scope (installer hygiene, not agent knowledge); that ruling stands, so this goes the same way
