---
name: A model reviewer flagged most clean commits; a confidence cut also cut recall
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
A model reviewer raised at least one finding on 60% of clean commits. Keeping only findings at confidence 0.7 or higher cut false alarms to 0.02 per clean commit, but recall fell to about 9%.

## Sources
- notes/items/arxiv-org-abs-2611-06950.md: Section 5.4; the precision estimate is model-judged on 36 samples with no human check

## History
- 2026-11-17 b82: created from the KG-AST budgeted CI and review paper (arXiv 2611.06950)
