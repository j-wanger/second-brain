---
name: Give the reflector a closed set of failure kinds
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Label each failed example with one of a fixed set of failure kinds, such as missed tool call, wrong tool, missing or wrong parameters, or right parameters with wrong values, and give the reflector those labels.

## Sources
- notes/items/arxiv-org-abs-2604-19821.md: JTPRO Sec. 4; the labels come from call-level grading against a gold trace

## History
- 2026-11-17 b70: created from JTPRO
