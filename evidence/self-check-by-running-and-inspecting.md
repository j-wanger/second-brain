---
name: Without tests, run the output and inspect it against an inferred property
kind: technique
attached_to:
  - {to: self-correction-needs-external-signal, as: technique}
---
When no tests exist, have the model infer an expected property (such as a column count), run the query, look at the first rows, explain the code, then judge whether it is right.

## Sources
- notes/items/arxiv-org-abs-2304-05128.md: Section 4, text-to-SQL setting

## History
- 2026-11-16 b49: created from Self-Debugging
