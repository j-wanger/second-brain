---
name: Low-information failures look the same for flakes and real bugs
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence-}
---
Signature matching failed on AssertionError and NullPointerException failures: one assertion line fails the same way for a flake and for a real bug. The authors' fix is richer failure output.

## Sources
- notes/items/arxiv-org-abs-2401-15788.md: the paper's discussion of where matching fails

## History
- 2026-11-17 b82: created from the flaky failure classifier evaluation (arXiv 2401.15788)
