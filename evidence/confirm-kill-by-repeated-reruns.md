---
name: Count a planted-bug kill only if it fails on every rerun
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Rerun each test that kills a planted bug many times (20 in one study) and keep the kill only if it fails every time, so a flaky failure is not counted as a true failure.

## Sources
- notes/items/arxiv-org-abs-2401-15788.md: section III-A, how 149,909 true failures were built from PIT mutation testing

## History
- 2026-11-17 b82: created from the flaky failure classifier evaluation (arXiv 2401.15788)
