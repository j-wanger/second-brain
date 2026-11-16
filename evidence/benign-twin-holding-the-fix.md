---
name: Pair each planted-defect case with a benign twin holding the fix
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Pair each planted-defect case with a benign control that holds the complete fix, so a reviewer that blocks the control scores a false positive.

## Sources
- notes/items/arxiv-org-abs-2608-25730.md: MalPR-Bench, 89 malicious PRs and 50 paired benign controls

## History
- 2026-11-16 b33: created from the verdict-diagnosis PR review paper
