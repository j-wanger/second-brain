---
name: Excluding one contaminated run erased a significant gap
kind: finding
attached_to:
  - {to: verify-arm-isolation, as: evidence+}
---
An audit excluded one baseline run whose findings appeared 92% verbatim in the script that wrote the files; an earlier 28.6 against 24.6 (p=.008) gap became 1.5pp and not significant.

## Sources
- notes/items/arxiv-org-abs-2610-01471.md: Section 4.1 audit; the earlier headline is still in the author's tool README

## History
- 2026-11-16 b65: created from the cross-model review paper
- 2026-11-19 b169: moved from check-the-scoring-instrument to verify-arm-isolation (consolidation): member of the new idea verify-arm-isolation
