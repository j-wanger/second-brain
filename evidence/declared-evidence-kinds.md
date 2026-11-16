---
name: Each requirement declares the kinds of evidence it needs
aliases: [Needs field]
kind: technique
attached_to:
  - {to: score-each-demand, as: technique}
---
Each requirement names the kinds of evidence it needs (implementation, unit test); the check marks each missing kind with a minus and each unwanted kind with a plus, and exits non-zero on any defect.

## Sources
- notes/items/gh-itsallcode-openfasttrace.md: OpenFastTrace's Needs list and plain-text report line

## History
- 2026-11-16 b8: created from OpenFastTrace
