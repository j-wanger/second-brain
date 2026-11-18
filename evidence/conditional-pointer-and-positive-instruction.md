---
name: Conditional pointers and positive instructions were followed more than bare lines and bans
kind: finding
attached_to:
  - {to: match-instruction-form-to-failure, as: evidence+}
---
A conditional pointer (Before X, read Y) was followed 10/12 against 3/12 for bare or descriptive index lines; prohibitions gave 0/48 violations but reached the preferred target 28/48, against 48/48 for a positive instruction.

## Sources
- sources/repos/intel__dokimi.md: research records X016 and F013; synthetic fixtures, two models; real-repository transfer untested

## History
- 2026-11-17 b132: created from the dokimi repository
