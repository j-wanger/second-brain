---
name: Try a richer, costlier input only when the cheaper one fails its check
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
Run extraction on a ladder of richer, costlier input representations; each rung runs only if the previous result failed its deterministic check, and the kept result is one that passes, else the one with the smallest gap.

## Sources
- sources/repos/AlexITC__expense-tracker.md: StatementExtractionService.scala and AiStatementExtractor.scala; four rungs from plain PDF text to custom document parsing; unmeasured

## History
- 2026-11-17 b87: created from the expense-tracker repo note
