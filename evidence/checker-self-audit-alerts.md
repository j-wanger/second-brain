---
name: Alert on rules that nearly always fail or never judge
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Flag any checker rule failing at a rate of 0.9 or more over at least 3 judged runs as a probable checker bug, and flag rules that never judged anything, since an over-narrow precondition only shrinks the denominator.

## Sources
- sources/repos/dangtruong01__swe-cc-arxiv.md: compliance/report/alerts.py; "silence must be earned" (unmeasured)

## History
- 2026-11-17 b121: created from the SWE-CC repo study
