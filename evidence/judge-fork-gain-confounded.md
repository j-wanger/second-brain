---
name: A judge-model fork's benchmark gain cannot be credited to the judges
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
  - {to: record-harness-version, as: evidence+}
---
A fork routing small decisions to judge models scored 68.2% against its base harness's 58.7% on a terminal benchmark (88 tasks x 3), but the control was a different base version, many non-judge features shipped, and no point was ablated.

## Sources
- notes/items/gh-qybaihe-mu.md: the authors' method doc lists these confounds; not reproduced

## History
- 2026-11-16 b38: created from mu
