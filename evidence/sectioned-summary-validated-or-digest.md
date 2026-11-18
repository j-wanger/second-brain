---
name: Validate a model's checkpoint summary against fixed sections, else use the digest
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
A model-written checkpoint summary must carry seven fixed sections (three goal horizons, constraints, progress, key decisions, critical context); code validates it, and any invalid summary or hook error falls back to the deterministic digest.

## Sources
- sources/repos/sydches__yuj.md: checkpoint_summary.py and docs/compaction.md; trace-derived file facts are appended after validation (unmeasured)

## History
- 2026-11-18 b158: created from the Yuj repo study
