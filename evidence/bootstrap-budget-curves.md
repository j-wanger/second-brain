---
name: Estimate many budget settings from one large sample tree
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Draw one large tree of programs, feedback and repairs per task, then bootstrap 1,000 sub-trees per budget setting to estimate pass rates at many budgets without new samples.

## Sources
- notes/items/arxiv-org-abs-2306-09896.md: sample-and-estimate.py search()
- sources/repos/theoxo__self-repair.md: paper/analysis/sample-and-estimate.py; grid of initial samples and repairs per failure against a no-repair baseline of 1 to 50 samples, seed 2023

## History
- 2026-11-16 b49: created from Is Self-Repair a Silver Bullet
- 2026-11-18 b159: Sources line from the self-repair repo study; statement unchanged
