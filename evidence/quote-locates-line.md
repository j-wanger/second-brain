---
name: The reviewer quotes code and code finds its line
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
Each review comment quotes the existing code; deterministic code finds the quote in the diff hunks, then in the file, to compute the line number. A small model call is only the fallback.

## Sources
- notes/items/gh-alibaba-open-code-review.md: diff/resolver.go; unmeasured
- sources/repos/alibaba__open-code-review.md: diff/resolver.go matches the quoted existing_code against hunks, then the file, then a re-location prompt, else line 0

## History
- 2026-11-16 b36: created from the ocr repo
- 2026-11-17 b112: Sources line from the open-code-review repo study
