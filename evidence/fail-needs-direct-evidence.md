---
name: "A fail needs direct evidence; indirect evidence gives a warning"
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
Per failure family, a code rule states what direct evidence a fail needs, such as a keyboard-caused focus event in the same step; a fail with only indirect evidence becomes a warning.

## Sources
- notes/items/arxiv-org-abs-2607-03100.md: 870 lines of hand-written special cases
- notes/items/arxiv-org-abs-2607-03100.md: a resolvable cited path proves the field exists, not that it supports the claim, so the per-family rules do the real work
- sources/repos/gasper60ti__flow-a11y.md: fail_confidence_validator.py records the original and the validated status for every fail

## History
- 2026-11-16 b42: created from Flow-A11y
- 2026-11-16 b42: the source's stated limit of path resolution added
- 2026-11-17 b126: Sources line added from the flow-a11y repo study
