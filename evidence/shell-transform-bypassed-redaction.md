---
name: An agent bypassed redaction with a shell transform and the leak scan missed it
kind: finding
attached_to:
  - {to: keep-private-values-out-of-context, as: evidence-}
  - {to: check-the-scoring-instrument, as: evidence+}
---
A real model, seeing its file reads pseudonymized, dumped a log with sed -n l, whose octal escapes and line wraps matched no redaction rule; a plain-matching leak scan reported 0 leaks.

## Sources
- sources/repos/lemonadesaltbagel__veil.md: docs/RESEARCH.md; one observed bypass, caught only because a guard found real values in returned thinking; the authors pair redaction with command policy and decoding

## History
- 2026-11-18 b138: created from the veil repo study
