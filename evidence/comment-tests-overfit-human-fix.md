---
name: Tests written with the human fix in view overfit to it
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence+}
---
A model given a review comment plus the file before and after the human fix wrote tests that overfit to that exact fix; a sample check found 84% agreement on 50 tests.

## Sources
- notes/items/arxiv-org-abs-2603-23448.md: c-CRAB, the paper's TextField example

## History
- 2026-11-16 b17: created from c-CRAB
