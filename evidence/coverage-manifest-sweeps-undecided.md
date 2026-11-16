---
name: Give every selected item a terminal state and sweep the undecided into failed
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Every selected item ends completed, reused, waived or failed; a finalize step sweeps undecided items into failed, and the overall state sets the exit code.

## Sources
- notes/items/arxiv-org-abs-2608-09290.md: internal/session/manifest.go
- notes/items/gh-alibaba-open-code-review.md: the repo's manifest registers the selected set before dispatch; failures carry one fixed class (provider, timeout, cancelled, configuration, input, budget, panic, unknown)

## History
- 2026-11-16 b33: created from OpenCodeReview
- 2026-11-16 b36: Sources line from the ocr repo
