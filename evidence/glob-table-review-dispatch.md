---
name: Map each changed file to a review checklist by an ordered glob table
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Dispatch review deterministically: an ordered glob table, first match wins, maps each changed file to a checklist, with layered overrides, and fixed filters drop binaries, generated code and over-size diffs.

## Sources
- notes/items/arxiv-org-abs-2608-09290.md: OpenCodeReview paper 3.2 and system_rules.go; the shipped code also groups files by a model call, so dispatch is not fully deterministic
- notes/items/gh-alibaba-open-code-review.md: system_rules.json maps globs to about 64 rule documents, first match wins

## History
- 2026-11-16 b33: created from OpenCodeReview
- 2026-11-16 b36: Sources line from the ocr repo
