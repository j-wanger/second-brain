---
name: Planning intended tests first left fewer broken tests
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence+}
---
Generated-test failure rates (compile, execution, wrong oracle, stub) were 32.7% zero-shot, 21.5% with intention planning, 26.6% with one round of mutation feedback and 30.7% for Panta.

## Sources
- notes/items/arxiv-org-abs-2610-32548.md: section 6; failure rates only, no per-strategy catch rates; wrong assertions were 623 rows, 15.6% of excluded rows

## History
- 2026-11-16 b56: created from ObligBench
