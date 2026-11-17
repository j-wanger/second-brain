---
name: Keep planted bugs stealthy and retire problems that are fully solved
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Accept a planted bug only if the existing upstream suite still passes on the buggy version, and retire problems that two reference models both fully solve, so the set keeps headroom.

## Sources
- notes/items/arxiv-org-abs-2605-15229.md: PBT-Bench section 3.3; bugs proposed by a model design agent and reviewed by the authors
- sources/repos/ElliotXinqiWang__PBTbench.md: DATASHEET reference-model gate and check_infra.py (existing tests pass on the buggy library); difficulty labels fixed before any model evaluation

## History
- 2026-11-16 b26: created from PBT-Bench
- 2026-11-17 b92: Sources line from the PBT-Bench repo study
