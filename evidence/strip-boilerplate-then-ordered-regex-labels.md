---
name: Label text by stripping boilerplate, then ordered regex rules
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
  - {to: grader-surfaces-uncertainty, as: technique}
---
Label reviewer output without a model judge: strip known boilerplate first (one footer had caused 806 false positives), then apply ordered regex rules where the first match wins, and leave unmatched text unlabeled.

## Sources
- notes/items/arxiv-org-abs-2608-21311.md: scripts/parse_coderabbit_severity.py

## History
- 2026-11-17 b84: created from the AI-to-AI code review study
