---
name: Dedupe proposals before validation and log every rejection with its reason
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Before costly full validation, drop proposals whose text duplicates another; log each unselected proposal as rejected with its reason: failed acceptance, dropped by selection, or duplicate.

## Sources
- notes/items/arxiv-org-abs-2610-36774.md: src/gepa/core/engine.py _run_reflective_batch

## History
- 2026-11-16 b27: created from the batched GEPA paper
