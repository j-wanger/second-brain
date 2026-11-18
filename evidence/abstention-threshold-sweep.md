---
name: Sweep the abstention threshold and read answerability from a label
kind: technique
attached_to:
  - {to: abstain-when-unsupported, as: technique}
---
Score abstention by sweeping a lexical-coverage threshold from 0.0 to 1.0, reporting coverage, false-supported and false-abstention rates, and read answerability from a structured label (answerable, insufficient, conflicting, partial), never from answer wording.

## Sources
- sources/repos/akitaonrails__ai-memory.md: ai-memory abstention eval (unmeasured)

## History
- 2026-11-17 b111: created from the ai-memory repo study
