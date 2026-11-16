---
name: Run a zero-feedback and a seed-reset control for any optimizer
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
For any optimizer, run two cheap controls: a zero-feedback mutation baseline, showing whether reflection beats blind proposals, and a seed-reset row, showing whether building on the parent matters.

## Sources
- notes/items/arxiv-org-abs-2610-41157.md: the paper argues every optimizer needs both

## History
- 2026-11-16 b19: created from the lineage-versus-feedback factorial
