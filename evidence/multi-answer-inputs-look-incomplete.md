---
name: "Spec checks misread multi-answer inputs as incompleteness"
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Of 48 formal specs checked by whether a test verifies the exact expected output, 43 were complete; the remaining five were inputs with several valid answers, flagged as non-determinism rather than incompleteness.

## Sources
- notes/items/gh-microsoft-intent-formalization.md: F* AutoCLRS README

## History
- 2026-11-16 b28: created, from intent-formalization
