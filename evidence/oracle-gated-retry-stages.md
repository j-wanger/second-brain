---
name: Retry stages gated on hidden test results
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
In one code-generation study, each later stage ran only after the hidden grading tests failed, so the second attempt was selected by the grader, with no retry-without-tests control.

## Sources
- notes/items/arxiv-org-abs-2402-13521.md: read in the code by the note; at temperature 0 it may matter little (inferred)

## History
- 2026-11-16 b49: created from TGen
- 2026-11-16 f-b49: moved from bound-eval-sandbox-by-information to check-the-scoring-instrument (verifier b49, log 7316)
