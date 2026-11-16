---
name: A study's token log recorded almost no input tokens
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
In a tokens-to-success study, the localization results held 72 rows with mean input tokens 7.6 and maximum 14, so its cost deltas are unusable though success directions stand.

## Sources
- notes/items/arxiv-org-abs-2608-13568.md: the note's check of the raw results; cause inferred (a proxy or cache made input tokens read near zero)

## History
- 2026-11-16 b30: created from the LSP-versus-grep study
