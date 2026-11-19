---
name: Report a selector's recall over selective runs only
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
  - {to: check-the-scoring-instrument, as: technique}
---
Report a test selector's recall over the runs where it actually selected, because fallback full-suite runs catch every failure and inflate the rate.

## Sources
- notes/items/gh-pramodbasavarajmenasi-siftwise.md: the shadow-mode report
- sources/repos/PramodBasavarajMenasi__siftwise.md: docs/eval-methodology.md selective-only figures

## History
- 2026-11-16 b38: created from siftwise
- 2026-11-17 b102: Sources line from the siftwise repo study
- 2026-11-19 b169: moved from check-the-scoring-instrument to measure-checker-on-a-panel (consolidation): measures a test selector's misses only where it selected, beside the selector-validation siblings on this idea
- 2026-11-19 f-b169: verifier b169 (log 22716): restored to check-the-scoring-instrument (technique), kept on measure-checker-on-a-panel: the fix is a denominator in metric code that silently printed an inflated recall
