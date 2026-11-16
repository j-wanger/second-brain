---
name: "Most failed runs ended on a step that looked fine"
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
  - {to: label-first-unrecoverable-step, as: evidence-}
---
84% of failed agent runs ended on a step that looked fine, and about 43% of failed runs had no single turning point.

## Sources
- notes/items/arxiv-org-abs-2609-17930.md: v1 preprint; numbers preliminary

## History
- 2026-11-16 b42: created from the first-mistake localization preprint
