---
name: Score partial credit and compare arms by an exact sign test
kind: technique
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: technique}
---
Score each patch by the share of fail-to-pass tests it makes pass, compare arms with an exact sign test on non-tied tasks, and add a repository-cluster bootstrap as a sensitivity check.

## Sources
- notes/items/arxiv-org-abs-2608-26218.md: Section 3; partial credit gives more non-tied pairs than pass or fail

## History
- 2026-11-16 b54: created from Same Model, Different Harness
