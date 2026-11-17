---
name: Build a grader from small detectors that abstain outside their class
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Write the grader as an expression (any, all, k-of-n) over small detectors, each checking one failure class and abstaining otherwise, tiered as static checks, execution, then narrow model questions. Pass means no known drawback found, not correct.

## Sources
- notes/items/arxiv-org-abs-2610-11464.md: Sec 3.1 and App C; a final MBPP+ grader is any of spec_mismatch, crash, returns_not_print_only

## History
- 2026-11-16 b56: created from the evolved-grader paper
