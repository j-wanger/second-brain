---
name: Label a failure flaky only if it matches a past flake and no true failure
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Build a failure signature from the exception type plus normalised stack lines, dropping the message and run-varying frames. Call a failure flaky only if it matches an earlier flaky failure and no true failure; anything else goes to a developer.

## Sources
- notes/items/arxiv-org-abs-2401-15788.md: sections II-A and IV-B; TextBasedMatching.ipynb, exact string equality

## History
- 2026-11-17 b82: created from the flaky failure classifier evaluation (arXiv 2401.15788)
