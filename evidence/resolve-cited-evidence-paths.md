---
name: "Resolve each cited evidence path and downgrade unsupported fails"
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
Walk each dotted or indexed path a judge cites through the evidence record; a missing key, out-of-range index or empty value is unresolved, and a fail or warning with no resolved support is downgraded to incomplete.

## Sources
- notes/items/arxiv-org-abs-2607-03100.md: a resolver of about 160 lines

## History
- 2026-11-16 b42: created from Flow-A11y
