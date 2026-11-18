---
name: Model perplexity on code was not linked to its health score
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence+}
---
Across 5,000 contest solutions, model perplexity had no practically meaningful link to the code-health score (Cliff's delta at most 0.14, mixed direction).

## Sources
- notes/items/arxiv-org-abs-2601-02200.md: RQ1, Table 1
- sources/repos/codescene-research__ai-friendliness-forge-2026.md: RQ1 notebook: after outlier removal, tiny mixed-sign differences for three of five models, negligible effect

## History
- 2026-11-17 b74: created from the CodeHealth refactoring study
- 2026-11-17 b119: Sources line from the ai-friendliness-forge-2026 analysis repo; statement unchanged
