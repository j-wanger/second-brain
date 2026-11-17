---
name: Pin each graded result to the test item version it saw
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Version each test item: an edit closes the current row and writes a new one. Each graded run records the item version and expected answer it was graded against, so a changed item does not silently change old results.

## Sources
- notes/items/gh-langfuse-langfuse.md: Langfuse dataset items carry validFrom and validTo; experiment rows store the item version and expected output; unmeasured
- notes/items/arxiv-org-abs-2610-33389.md: Sec. IV-D; a repaired input gets a new version and input hash, old predictions are not reused for it
- notes/items/gh-arize-ai-phoenix.md: Phoenix keeps each dataset as an append-only revision log (create, patch, delete, content hash); an experiment pins one dataset version; unmeasured

## History
- 2026-11-16 b22: created from Langfuse
- 2026-11-16 b34: Sources line from OneCodeReviewBench
- 2026-11-16 b68: Sources line from Arize Phoenix
