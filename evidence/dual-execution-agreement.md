---
name: Select samples by agreement with model-written tests
kind: technique
attached_to:
  - {to: coverage-then-selection, as: technique}
---
Have the model write tests, run every sample on every test, group solutions by the exact set of tests they pass, score each group as tests passed times the square root of group size, and return the top group.

## Sources
- notes/items/arxiv-org-abs-2207-10397.md: CodeT src/agreement.py; the square root was chosen by ablation so many duplicate wrong samples cannot win
- sources/repos/microsoft__TiCoder.md: src/code_ranking.py reuses CodeT's ranking to order candidates before and after each user answer, scoring each pass-set cluster by the square root of its size times tests passed

## History
- 2026-11-17 b74: created from CodeT
- 2026-11-18 b141: Sources line from the TiCoder repo study
