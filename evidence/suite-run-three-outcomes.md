---
name: Classify a generated suite's run as infrastructure, regenerate or real
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Classify each run of a generated test suite three ways: no per-test evidence means an infrastructure failure; tests crashing in their own code past an 80% share means regenerate; only the rest counts as a real result.

## Sources
- notes/items/arxiv-org-abs-2610-13065.md: generated_suite_quality.py

## History
- 2026-11-16 b34: created from the TestSuiteBench paper
