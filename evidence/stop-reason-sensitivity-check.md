---
name: Record a stop reason per run so guard-stopped runs can be dropped in a sensitivity check
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Fit each model separately and record a stop reason on every run, so a sensitivity check can drop guard-stopped runs; here one model's effect lost significance without its 103 guard-stopped runs.

## Sources
- notes/items/arxiv-org-abs-2610-21914.md: the paper's analysis; the note recommends it

## History
- 2026-11-16 b64: created from the pre-registered CodeHealth token-cost study
