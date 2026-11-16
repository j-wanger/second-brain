---
name: Withholding one hunk of the reference gave mostly false weak-test flags
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence-}
---
A partial control (the reference patch with one hunk withheld) on 60 SWE-bench Verified instances gave 11 flags but only 2 real weak tests; most withheld hunks were cleanup or behaviour-preserving refactors.

## Sources
- notes/items/gh-bugyal-skeptic.md: decisions D11 to D14; the author calls it a ceiling, since deciding a withheld refactor is equivalent is undecidable in general; coverage instrumentation named as the only way up

## History
- 2026-11-16 b21: created from skeptic
