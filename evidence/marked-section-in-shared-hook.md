---
name: Install into a shared hook as a marked section
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Append a tool's hook code to a shared hook file as a section between start and end markers, beside other tools' code; removal cuts only that section and deletes the file when only a shebang remains.

## Sources
- notes/items/gh-re-cinq-shift-log.md: internal/git/hooks.go, about 60 lines; unmeasured

## History
- 2026-11-16 b47: created from the shift-log study
