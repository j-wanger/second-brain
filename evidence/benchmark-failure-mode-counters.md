---
name: Count failure modes per task beside the pass rate
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Beside the pass rate, a benchmark harness counts per task malformed responses, lazy placeholder comments by regex, syntax and indentation errors, exhausted context and test timeouts, and reports the share of well-formed cases.

## Sources
- sources/repos/Aider-AI__aider.md: benchmark/benchmark.py; unmeasured

## History
- 2026-11-17 b87: created from the aider repo note
