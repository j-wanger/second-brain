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
- sources/repos/da-123-snake__Mutantion-Generation-Study.md: function.py replaces the model's reported line number by searching nearby lines for the mutant's quoted original code

## History
- 2026-11-16 b36: created from the ocr repo
- 2026-11-17 b112: Sources line from the open-code-review repo study
- 2026-11-17 b121: Sources line from the mutant-generation study repo
