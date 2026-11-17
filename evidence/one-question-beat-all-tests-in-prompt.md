---
name: One answered test question matched all hidden tests in the prompt
kind: finding
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: evidence+}
---
For one model on MBPP, a single pass-fail test question scored about the same as all hidden tests in the prompt (81.56% against 80.88%), under a simulator whose pruning shields code passing the hidden tests.

## Sources
- notes/items/arxiv-org-abs-2404-10100.md: Sec. VIII-C

## History
- 2026-11-16 b49: created from TiCoder
- 2026-11-16 f-b49: renamed and restated as about the same, under a simulator that shields correct code (verifier b49, log 7335)
