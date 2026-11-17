---
name: Oracle accuracy varied far more by bug than by model
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
---
In requirement-derived oracle accuracy, the spread across bugs dwarfed the spread across models: one bug got F1 1.00 for all five models, another 0.20-0.55.

## Sources
- notes/items/arxiv-org-abs-2607-10277.md: Table 3, 10 bugs

## History
- 2026-11-17 b79: created from the business-requirements oracle pilot
