---
name: Classify a generated suite's run as infrastructure, regenerate or real
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Classify each run of a generated test suite three ways: no per-test evidence means an infrastructure failure; tests crashing in their own code past an 80% share means regenerate; only the rest counts as a real result.

## Sources
- notes/items/arxiv-org-abs-2610-13065.md: generated_suite_quality.py
- sources/repos/eth-sri__testsuitebench.md: generated_suite_quality.py; a low pass rate on the reference is kept as spec evidence; one malformed shebang disabled 24 of 33 tests

## History
- 2026-11-16 b34: created from the TestSuiteBench paper
- 2026-11-17 b124: Sources line from the TestSuiteBench repo study
