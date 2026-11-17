---
name: Estimate many budget settings from one large sample tree
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Draw one large tree of programs, feedback and repairs per task, then bootstrap 1,000 sub-trees per budget setting to estimate pass rates at many budgets without new samples.

## Sources
- notes/items/arxiv-org-abs-2306-09896.md: sample-and-estimate.py search()

## History
- 2026-11-16 b49: created from Is Self-Repair a Silver Bullet
