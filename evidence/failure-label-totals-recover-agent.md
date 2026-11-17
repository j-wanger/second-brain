---
name: Weak single failure labels still add up to the right culprit
kind: finding
attached_to:
  - {to: error-analysis-before-evaluators, as: evidence+}
---
Single model labels of which agent caused a failure were often wrong, but their totals over many logs recovered the agent that failed most, so act on counts rather than on one label.

## Sources
- notes/items/arxiv-org-abs-2505-00212.md: Who&When, Finding 6

## History
- 2026-11-17 b76: created from Who&When
