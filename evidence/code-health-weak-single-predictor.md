---
name: Code health split outcomes first but classified them poorly
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence+}
---
In decision trees over code health, perplexity and size, health was the root split in all five (near 8.3 to 9.2), but AUC was only 0.54 to 0.57; the odds ratio for passing was 1.2 to 1.4 per standard deviation.

## Sources
- notes/items/arxiv-org-abs-2601-02200.md: RQ3, Table 4, five medium open models on contest code
- sources/repos/codescene-research__ai-friendliness-forge-2026.md: RQ3 notebook prints cross-validated AUC 0.554 to 0.586 and odds ratios 1.215 to 1.421 per standard deviation, slightly above the range stated here

## History
- 2026-11-17 b74: created from the CodeHealth refactoring study
- 2026-11-17 b119: Sources line from the ai-friendliness-forge-2026 analysis repo; statement unchanged
