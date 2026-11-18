---
name: "Resolve each cited evidence path and downgrade unsupported fails"
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
Walk each dotted or indexed path a judge cites through the evidence record; a missing key, out-of-range index or empty value is unresolved, and a fail or warning with no resolved support is downgraded to incomplete.

## Sources
- notes/items/arxiv-org-abs-2607-03100.md: a resolver of about 160 lines
- sources/repos/gasper60ti__flow-a11y.md: evidence_refs.py and dynamic_wcag_analyzer.py; a verdict contradicting the pre-gate is also flagged

## History
- 2026-11-16 b42: created from Flow-A11y
- 2026-11-17 b126: Sources line added from the flow-a11y repo study
