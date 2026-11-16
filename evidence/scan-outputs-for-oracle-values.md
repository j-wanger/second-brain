---
name: "Scan generated outputs for hidden oracle values before scoring"
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Before scoring, scan the artifacts a system generated for the hidden oracle's values, so a leaked label is caught as a tripwire rather than counted as a correct answer.

## Sources
- notes/items/arxiv-org-abs-2607-03100.md: a leakage check before scoring

## History
- 2026-11-16 b42: created from Flow-A11y
