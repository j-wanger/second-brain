---
name: Check extracted rows against the document's own arithmetic
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Check a model's extraction against the document's own arithmetic, such as a running-balance chain or opening balance plus transactions equalling closing within 0.01 under either sign convention, and send the mismatch back as retry feedback.

## Sources
- sources/repos/AlexITC__expense-tracker.md: AiStatementExtractor.scala; the failure message states the sum and the gap; unmeasured

## History
- 2026-11-17 b87: created from the expense-tracker repo note
