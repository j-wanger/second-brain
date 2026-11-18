---
name: Memory systems rarely noticed that a later session made a memory outdated
kind: finding
attached_to:
  - {to: drop-stale-before-exposure, as: evidence+}
---
On a benchmark where later sessions implicitly outdate earlier user state, five memory systems scored 5.1 to 17.8 overall and long-context models 2.6 to 55.2; a write-time invalidation pipeline reached 68.0.

## Sources
- sources/repos/icedreamc__STALE.md: authors' own benchmark and method; the pipeline trailed the best model on implicit policy adaptation (32.0 vs 71.0); some settings truncated to fit context; sample counts and judge not stated in the README

## History
- 2026-11-17 b132: created from the STALE repository
