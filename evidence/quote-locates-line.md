---
name: The reviewer quotes code and code finds its line
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
Each review comment quotes the existing code; deterministic code finds the quote in the diff hunks, then in the file, to compute the line number. A small model call is only the fallback.

## Sources
- notes/items/gh-alibaba-open-code-review.md: diff/resolver.go; unmeasured

## History
- 2026-11-16 b36: created from the ocr repo
