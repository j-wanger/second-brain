---
name: Flaky failures nearly always repeat an earlier flaky signature
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
Of 80,530 flaky failures in 22 Java projects, only 123 never matched another flaky failure in the same project; there were 763 distinct flaky signatures.

## Sources
- notes/items/arxiv-org-abs-2401-15788.md: RQ1, Table II; flakes from 10,000 reruns, one code revision

## History
- 2026-11-17 b82: created from the flaky failure classifier evaluation (arXiv 2401.15788)
