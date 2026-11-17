---
name: Run secret detectors as a chain and sort findings by severity
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Run secret detectors in order: filename regexes, then base64 entropy at or above 4.5 with hex and card numbers, then phrase regexes; a severity threshold sorts each finding into a failure or a warning.

## Sources
- notes/items/gh-thoughtworks-talisman.md: detector/chain.go, 47 filename regexes; unmeasured

## History
- 2026-11-16 b47: created from the Talisman study
