---
name: Select samples by agreement with model-written tests
kind: technique
attached_to:
  - {to: coverage-then-selection, as: technique}
---
Have the model write tests, run every sample on every test, group solutions by the exact set of tests they pass, score each group as tests passed times the square root of group size, and return the top group.

## Sources
- notes/items/arxiv-org-abs-2207-10397.md: CodeT src/agreement.py; the square root was chosen by ablation so many duplicate wrong samples cannot win

## History
- 2026-11-17 b74: created from CodeT
